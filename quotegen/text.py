from nltk.corpus import wordnet
from rake_nltk import Rake


def generate_hashtags(quote, author, title, extra):
    keywords = extract_keywords(quote)
    merged_list = [*extra, title, author.replace(" ", ""), *keywords]

    return merged_list


def filter_hashtags(hashtag):
    filtered_hashtags = []
    for item in hashtag:
        if item in filtered_hashtags:
            print(f'duplicate - {item}')
        filtered_hashtags.append(f"#{item} ")
    return "".join(filtered_hashtags)


def extract_keywords(quote):
    rake_nltk_var = Rake(max_length=2, include_repeated_phrases=False)
    rake_nltk_var.extract_keywords_from_text(quote)
    keyword_extracted = rake_nltk_var.get_ranked_phrases()[:3]
    keywords = []
    for keyword in keyword_extracted:
        keywords.append(keyword.replace(" ", ""))
    return keywords


def get_synonym(word):
    synonyms = [word]
    syns_list = wordnet.synonyms(word)
    for syn_list in syns_list:
        for syn in syn_list:
            synonyms.append(syn.replace("_", ""))
    return synonyms[:5]
