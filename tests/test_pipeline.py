import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from quotegen import pipeline


class PipelineTests(unittest.TestCase):
    def test_pipeline_creates_directories_and_uploads_only_when_requested(self):
        previous = os.getcwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                with patch.dict(os.environ, {'PEXELS_API_KEY': 'fake'}), \
                        patch('dotenv.load_dotenv'), \
                        patch('quotegen.media.render.get_random_audio', return_value='music.mp3'), \
                        patch('quotegen.quotes.get_zen_quotes', return_value=('Quote', 'Author', None)), \
                        patch('quotegen.text.extract_keywords', return_value=[]), \
                        patch('quotegen.media.download_video.download_category_video'), \
                        patch('quotegen.media.quote_image.create_quote_image'), \
                        patch('quotegen.media.render.overlay_quote_on_video') as render, \
                        patch('quotegen.files.delete'), \
                        patch('quotegen.publishing.upload.upload_video') as upload:
                    pipeline.run()
                    upload.assert_not_called()
                    self.assertTrue(Path('output').is_dir())
                    self.assertTrue(Path('downloads').is_dir())
                    self.assertEqual(render.call_args.args[-1], 'output/Author_quote.mp4')
                    pipeline.run(upload=True)
                    upload.assert_called_once()
            finally:
                os.chdir(previous)

    def test_audio_ignores_readme_and_hidden_files(self):
        from quotegen.media.render import get_random_audio
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'README.md').touch()
            Path(directory, '.DS_Store').touch()
            with self.assertRaisesRegex(ValueError, 'supported audio'):
                get_random_audio(directory)
            audio = Path(directory, 'track.mp3')
            audio.touch()
            self.assertEqual(get_random_audio(directory), str(audio))
