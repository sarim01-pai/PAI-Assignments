
allPosts = [
    {'id': 1, 'text': 'I LOVE the new #GuIPhone! Battery life is amazing.'},
    {'id': 2, 'text': 'My #GuIPhone is a total disaster. The screen is already broken!'},
    {'id': 3, 'text': 'Worst customer service ever from @GuIPhoneSupport. Avoid this.'},
    {'id': 4, 'text': 'The @GuIPhoneSupport team was helpful and resolved my issue. Great service!'},
]

PUNCTUATION_CHARS = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
STOPWORDS_SET = {'i', 'me', 'my', 'a', 'an', 'the', 'is', 'am', 'was', 'and', 
                 'but', 'if', 'or', 'to', 'of', 'at', 'by', 'for', 'with', 'this', 'that'}
POSITIVE_WORDS_SET = {'love', 'amazing', 'great', 'helpful', 'resolved'}
NEGATIVE_WORDS_SET = {'disaster', 'broken', 'worst', 'avoid', 'bad'}


def preprocessText(text, punctuationList, stopwordsSet):
    text = text.lower()

    for char in punctuationList:
        text = text.replace(char, " ")

    words = text.split()

    filtered_words = [word for word in words if word not in stopwordsSet]

    return filtered_words


def analyzePosts(postsList, punctuation, stopwords, positive, negative):
    processedPosts = []

    for post in postsList:
        cleaned = preprocessText(post['text'], punctuation, stopwords)

        score = 0
        for word in cleaned:
            if word in positive:
                score += 1
            elif word in negative:
                score -= 1

        processedPosts.append({
            'id': post['id'],
            'text': post['text'],
            'processedText': cleaned,
            'score': score
        })

    return processedPosts


def getFlaggedPosts(scoredPosts, sentimentThreshold=-1):
    return [post for post in scoredPosts if post['score'] <= sentimentThreshold]


def findNegativeTopics(flaggedPosts):
    topicCounts = {}

    for post in flaggedPosts:
        words = post['text'].split()
        for word in words:
            if word.startswith('#') or word.startswith('@'):
                topicCounts[word] = topicCounts.get(word, 0) + 1

    return topicCounts


scored = analyzePosts(allPosts, PUNCTUATION_CHARS, STOPWORDS_SET, POSITIVE_WORDS_SET, NEGATIVE_WORDS_SET)
flagged = getFlaggedPosts(scored, sentimentThreshold=-1)
topics = findNegativeTopics(flagged)


print("Processed Posts:\n", scored, "\n")
print("Flagged Negative Posts:\n", flagged, "\n")
print("Trending Negative Topics:\n", topics)
