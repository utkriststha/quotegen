import unittest
from unittest.mock import Mock, patch

from quotegen import quotes
from quotegen.media import download_video


class QuoteTests(unittest.TestCase):
    def test_new_quote_is_saved(self):
        quote = {'q': 'Example', 'a': 'Author'}
        response = Mock(status_code=200)
        response.json.return_value = [quote]
        with patch('quotegen.quotes.requests.get', return_value=response) as get, \
                patch('quotegen.quotes.load_used_quotes', return_value=[]), \
                patch('quotegen.quotes.save_used_quotes') as save:
            self.assertEqual(quotes.get_zen_quotes(), ('Example', 'Author', None))
        save.assert_called_once_with([quote])
        self.assertEqual(get.call_args.kwargs['timeout'], 30)

    def test_duplicate_quotes_have_bounded_retries_for_both_providers(self):
        for function, args, quote in [
            (quotes.get_zen_quotes, (), {'q': 'Example', 'a': 'Author'}),
            (quotes.get_random_quote, ('fake-key',),
             {'quote': 'Example', 'author': 'Author', 'category': 'life'}),
        ]:
            with self.subTest(provider=function.__name__):
                response = Mock(status_code=200)
                response.json.return_value = [quote]
                with patch('quotegen.quotes.requests.get', return_value=response) as get, \
                        patch('quotegen.quotes.load_used_quotes', return_value=[quote]), \
                        patch('quotegen.quotes.save_used_quotes') as save:
                    with self.assertRaisesRegex(RuntimeError, 'No unused quote'):
                        function(*args, max_attempts=2)
                self.assertEqual(get.call_count, 2)
                save.assert_not_called()

    def test_http_error_propagates_instead_of_returning_wrong_tuple(self):
        response = Mock(status_code=403)
        response.raise_for_status.side_effect = quotes.requests.HTTPError('Forbidden')
        with patch('quotegen.quotes.requests.get', return_value=response), \
                patch('quotegen.quotes.load_used_quotes', return_value=[]):
            with self.assertRaises(quotes.requests.HTTPError):
                quotes.get_zen_quotes()

    def test_download_connection_failure_has_clear_error(self):
        with patch('quotegen.media.download_video.requests.get', side_effect=download_video.requests.ConnectionError):
            with self.assertRaisesRegex(RuntimeError, 'Could not download'):
                download_video.download_category_video('fake', 'nature', 'unused.mp4')

    def test_download_stops_after_no_results(self):
        response = Mock()
        response.json.return_value = {'total_results': 0}
        with patch('quotegen.media.download_video.requests.get', return_value=response) as get:
            with self.assertRaisesRegex(RuntimeError, 'No videos found'):
                download_video.download_category_video('fake', 'nature', 'unused.mp4')
        self.assertEqual(get.call_count, 3)
