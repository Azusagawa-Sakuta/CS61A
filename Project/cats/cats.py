"""Typing test implementation"""

from utils import (
    lower,
    split,
    remove_punctuation,
    lines_from_file,
    count,
    deep_convert_to_tuple,
)
from ucb import main, interact, trace
from datetime import datetime
import random


###########
# Phase 1 #
###########


def pick(paragraphs, select, k):
    """Return the Kth paragraph from PARAGRAPHS for which the SELECT returns True.
    If there are fewer than K such paragraphs, return an empty string.

    Arguments:
        paragraphs: a list of strings representing paragraphs
        select: a function that returns True for paragraphs that meet its criteria
        k: an integer

    >>> ps = ['hi', 'how are you', 'fine']
    >>> s = lambda p: len(p) <= 4
    >>> pick(ps, s, 0)
    'hi'
    >>> pick(ps, s, 1)
    'fine'
    >>> pick(ps, s, 2)
    ''
    """
    # BEGIN PROBLEM 1
    "*** YOUR CODE HERE ***"
    qualified = [para for para in paragraphs if select(para)]
    if k >= len(qualified):
        return ''
    return qualified[k]
    # END PROBLEM 1


def about(subject):
    """Return a function that takes in a paragraph and returns whether
    that paragraph contains one of the words in SUBJECT.

    Arguments:
        subject: a list of words related to a subject

    >>> about_dogs = about(['dog', 'dogs', 'pup', 'puppy'])
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup!'], about_dogs, 0)
    'Cute Dog!'
    >>> pick(['Cute Dog!', 'That is a cat.', 'Nice pup.'], about_dogs, 1)
    'Nice pup.'
    """
    assert all([lower(x) == x for x in subject]), "subjects should be lowercase."

    # BEGIN PROBLEM 2
    "*** YOUR CODE HERE ***"
    def related_para(paragraph):
        para_w_o_punc = lower(remove_punctuation(paragraph))
        words = split(para_w_o_punc)
        for sub in subject:
            if sub in words:
                return True
        return False
    return related_para
    # END PROBLEM 2


def accuracy(typed, source):
    """Return the accuracy (percentage of words typed correctly) of TYPED
    compared to the corresponding words in SOURCE.

    Arguments:
        typed: a string that may contain typos
        source: a model string without errors

    >>> accuracy('Cute Dog!', 'Cute Dog.')
    50.0
    >>> accuracy('A Cute Dog!', 'Cute Dog.')
    0.0
    >>> accuracy('cute Dog.', 'Cute Dog.')
    50.0
    >>> accuracy('Cute Dog. I say!', 'Cute Dog.')
    50.0
    >>> accuracy('Cute', 'Cute Dog.')
    100.0
    >>> accuracy('', 'Cute Dog.')
    0.0
    >>> accuracy('', '')
    100.0
    """
    typed_words = split(typed)
    source_words = split(source)
    # BEGIN PROBLEM 3
    "*** YOUR CODE HERE ***"
    if len(typed_words) == 0:
        if len(source_words) == 0:
            return 100.0
        return 0.0
    correct_word = 0
    for i in range(len(typed_words)):
        if i < len(source_words) and typed_words[i] == source_words[i]:
            correct_word += 1
    return correct_word / len(typed_words) * 100
    # END PROBLEM 3


def wpm(typed, elapsed):
    """Return the words-per-minute (WPM) of the TYPED string.

    Arguments:
        typed: an entered string
        elapsed: an amount of time in seconds

    >>> wpm('hello friend hello buddy hello', 15)
    24.0
    >>> wpm('0123456789',60)
    2.0
    """
    assert elapsed > 0, "Elapsed time must be positive"
    # BEGIN PROBLEM 4
    "*** YOUR CODE HERE ***"
    return (len(typed) / 5) / (elapsed / 60)
    # END PROBLEM 4


################
# Phase 4 (EC) #
################


def memo(f):
    """A general memoization decorator."""
    cache = {}

    def memoized(*args):
        immutable_args = deep_convert_to_tuple(args)  # convert *args into a tuple representation
        if immutable_args not in cache:
            result = f(*immutable_args)
            cache[immutable_args] = result
            return result
        return cache[immutable_args]

    return memoized

x = 0
def memo_diff(diff_function):
    """A memoization function."""
    cache = {}
    def memoized(typed, source, limit):
        # BEGIN PROBLEM EC
        "*** YOUR CODE HERE ***"
        global x
        x += 1
        print("DEBUG:", x)
        tag = (typed, source)
        if (tag not in cache) or (tag in cache and cache[tag][1] < limit):
            result = diff_function(typed, source, limit)
            cache[tag] = [result, limit]
            return result
        return cache[tag][0]
        # END PROBLEM EC
    return memoized


###########
# Phase 2 #
###########

@memo
def autocorrect(typed_word, word_list, diff_function, limit):
    """Returns the element of WORD_LIST that has the smallest difference
    from TYPED_WORD based on DIFF_FUNCTION. If multiple words are tied for the smallest difference,
    return the one that appears closest to the front of WORD_LIST. If the
    difference is greater than LIMIT, return TYPED_WORD instead.

    Arguments:
        typed_word: a string representing a word that may contain typos
        word_list: a list of strings representing source words
        diff_function: a function quantifying the difference between two words
        limit: a number

    >>> ten_diff = lambda w1, w2, limit: 10 # Always returns 10
    >>> autocorrect("hwllo", ["butter", "hello", "potato"], ten_diff, 20)
    'butter'
    >>> first_diff = lambda w1, w2, limit: (1 if w1[0] != w2[0] else 0) # Checks for matching first char
    >>> autocorrect("tosting", ["testing", "asking", "fasting"], first_diff, 10)
    'testing'
    """
    # BEGIN PROBLEM 5
    "*** YOUR CODE HERE ***"
    if typed_word in word_list:
        return typed_word
    diff = {diff_function(typed_word, word_list[i], limit): i for i in range(len(word_list))[::-1]}
    if min(diff, key=abs) > limit:
        return typed_word
    return word_list[diff[min(diff, key=abs)]]
    # END PROBLEM 5


def furry_fixes(typed, source, limit):
    """A diff function for autocorrect that determines how many letters
    in TYPED need to be substituted to create SOURCE, then adds the difference in
    their lengths and returns the result.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of chars that must change

    >>> big_limit = 10
    >>> furry_fixes("nice", "rice", big_limit)    # Substitute: n -> r
    1
    >>> furry_fixes("range", "rungs", big_limit)  # Substitute: a -> u, e -> s
    2
    >>> furry_fixes("pill", "pillage", big_limit) # Don't substitute anything, length difference of 3.
    3
    >>> furry_fixes("roses", "arose", big_limit)  # Substitute: r -> a, o -> r, s -> o, e -> s, s -> e
    5
    >>> furry_fixes("rose", "hello", big_limit)   # Substitute: r->h, o->e, s->l, e->l, length difference of 1.
    5
    """
    # BEGIN PROBLEM 6
    if limit < 0:
        return 2147483648 + abs(limit)
    if not len(typed):
        return len(source)
    if not len(source):
        return len(typed)
    if typed[0] == source[0]:
        return furry_fixes(typed[1::], source[1::], limit)
    return 1 + furry_fixes(typed[1::], source[1::], limit-1)
    # END PROBLEM 6

@memo_diff
def minimum_mewtations(typed, source, limit):
    """A diff function for autocorrect that computes the edit distance from TYPED to SOURCE.
    This function takes in a string TYPED, a string SOURCE, and a number LIMIT.

    Arguments:
        typed: a starting word
        source: a string representing a desired goal word
        limit: a number representing an upper bound on the number of edits

    >>> big_limit = 10
    >>> minimum_mewtations("cats", "scat", big_limit)       # cats -> scats -> scat
    2
    >>> minimum_mewtations("purng", "purring", big_limit)   # purng -> purrng -> purring
    2
    >>> minimum_mewtations("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
    3
    """
    if limit <= 0: # Base cases should go here, you may add more base cases as needed.
        if limit == 0 and typed == source: return 0
        # BEGIN
        "*** YOUR CODE HERE ***"
        return 2147483647 + abs(limit)
        # END
    if not len(typed):
        return len(source)
    if not len(source):
        return len(typed)
    # Recursive cases should go below here
    i = 0
    while i < min(len(typed), len(source)) and typed[i] == source[i]:
        i += 1
    if i > 0:
        return minimum_mewtations(typed[i::], source[i::], limit)
    else:
        add = 1 + minimum_mewtations(typed[::], source[1::], limit-1) # Fill in these lines
        remove = 1 + minimum_mewtations(typed[1::], source[::], limit-1)
        substitute = 1 + minimum_mewtations(typed[1::], source[1::], limit-1)
        # BEGIN
        "*** YOUR CODE HERE ***"
        return min(add, remove, substitute)
        # END


# Ignore the line below
minimum_mewtations = count(minimum_mewtations)


def final_diff(typed, source, limit):
    """A diff function that takes in a string TYPED, a string SOURCE, and a number LIMIT.
    
    Heuristics used:
    1. Transposition: Swapping adjacent characters (e.g., 'hte' vs 'the') costs less than 2 substitutions.
    2. Keyboard Proximity: Substituting 'w' for 'e' costs less than substituting 'z' for 'e'.
    3. Double Letters: Missing a repeating character (e.g., 'shep' vs 'sheep') costs less than a standard deletion.
    """
    
    # 1. Setup Keyboard Layout for Proximity Checks
    # (Row, Col) mapping for standard QWERTY
    qwerty = [
        'qwertyuiop',
        'asdfghjkl',
        'zxcvbnm'
    ]
    key_loc = {}
    for r, row_str in enumerate(qwerty):
        for c, char in enumerate(row_str):
            key_loc[char] = (r, c)

    def get_sub_cost(c1, c2):
        """Returns lower cost if keys are physically close."""
        if c1 not in key_loc or c2 not in key_loc:
            return 1.5 # Non-alpha chars or unmapped chars have standard/high penalty
        
        r1, c1_pos = key_loc[c1]
        r2, c2_pos = key_loc[c2]
        
        # Manhattan distance approximation (with slight penalty for row change)
        dist = abs(r1 - r2) + abs(c1_pos - c2_pos)
        if dist <= 1: 
            return 0.5 # Adjacent keys
        elif dist <= 2:
            return 1.0 # Nearby keys
        else:
            return 1.5 # Far keys

    # 2. Memoization Dictionary
    memo = {}

    def helper(t, s, current_limit):
        # -- Base Cases --
        if current_limit < 0:
            return float('inf') # Exceeded limit
        if (t, s) in memo:
            # Only return memoized result if it's within our current potential budget
            # or if the memoized result is known to be small.
            # For simplicity in this context, we return the cached value.
            return memo[(t, s)]
        
        if len(t) == 0:
            return len(s)
        if len(s) == 0:
            return len(t)

        # -- Exact Match --
        if t[0] == s[0]:
            return helper(t[1:], s[1:], current_limit)

        # -- Heuristic 1: Transposition --
        # Check if adjacent chars are swapped: typed "ba", source "ab"
        transposition_cost = float('inf')
        if len(t) > 1 and len(s) > 1 and t[0] == s[1] and t[1] == s[0]:
            # We charge 0.5 for the swap (cheaper than 1 edit)
            cost = 0.5
            transposition_cost = cost + helper(t[2:], s[2:], current_limit - cost)

        # -- Heuristic 2: Substitution (Weighted by Key Distance) --
        cost_sub = get_sub_cost(t[0], s[0])
        # Only pursue substitution if it doesn't immediately break the limit
        sub_result = cost_sub + helper(t[1:], s[1:], current_limit - cost_sub)

        # -- Heuristic 3: Double Letter Omission (Deletion from Source) --
        # If source has 'ee' and typed has 'e', we consume one 'e' from source (deletion)
        # but charge less because it's a common mistake.
        cost_del = 1.0
        if len(s) > 1 and s[0] == s[1]:
            cost_del = 0.5 
        
        del_result = cost_del + helper(t, s[1:], current_limit - cost_del) # Deleting from source (adding to typed)
        
        # -- Standard Insertion (into Typed) --
        # Effectively deleting from typed string to match source
        add_result = 1.0 + helper(t[1:], s, current_limit - 1.0)

        # -- Aggregate Results --
        best = min(transposition_cost, sub_result, del_result, add_result)
        
        memo[(t, s)] = best
        return best

    # Start recursion
    return helper(typed, source, limit)



FINAL_DIFF_LIMIT = 6  # REPLACE THIS WITH YOUR LIMIT


###########
# Phase 3 #
###########


def report_progress(typed, source, user_id, upload):
    """Upload a report of your id and progress so far to the multiplayer server.
    Returns the progress so far.

    Arguments:
        typed: a list of the words typed so far
        source: a list of the words in the typing source
        user_id: a number representing the id of the current user
        upload: a function used to upload progress to the multiplayer server

    >>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
    >>> # The above function displays progress in the format ID: __, Progress: __
    >>> print_progress({'id': 1, 'progress': 0.6})
    ID: 1 Progress: 0.6
    >>> typed = ['how', 'are', 'you']
    >>> source = ['how', 'are', 'you', 'doing', 'today']
    >>> report_progress(typed, source, 2, print_progress)
    ID: 2 Progress: 0.6
    0.6
    >>> report_progress(['how', 'aree'], source, 3, print_progress)
    ID: 3 Progress: 0.2
    0.2
    """
    # BEGIN PROBLEM 8
    "*** YOUR CODE HERE ***"
    cnt = 0
    for i in range(len(typed)):
        if typed[i] == source[i]:
            cnt += 1
        else:
            break
    progress_dict = {'id': user_id, 'progress': cnt / len(source),}
    upload(progress_dict)
    return cnt / len(source)
    # END PROBLEM 8


def time_per_word(words, timestamps_per_player):
    """Return a dictionary {'words': words, 'times': times} where times
    is a list of lists that stores the durations it took each player to type
    each word in words.

    Arguments:
        words: a list of words, in the order they are typed.
        timestamps_per_player: A list of lists of timestamps including the time
                          the player started typing, followed by the time the
                          player finished typing each word.

    >>> p = [[75, 81, 84, 90, 92], [19, 29, 35, 36, 38]]
    >>> result = time_per_word(['collar', 'plush', 'blush', 'repute'], p)
    >>> result['words']
    ['collar', 'plush', 'blush', 'repute']
    >>> result['times']
    [[6, 3, 6, 2], [10, 6, 1, 2]]
    """
    tpp = timestamps_per_player  # A shorter name (for convenience)
    # BEGIN PROBLEM 9
    times = [[tpp[j][i + 1] - tpp[j][i] for i in range(len(words))] for j in range(len(timestamps_per_player))]  # You may remove this line
    # END PROBLEM 9
    return {'words': words, 'times': times}


def fastest_words(words_and_times):
    """Return a list of lists indicating which words each player typed fastests.

    Arguments:
        words_and_times: a dictionary {'words': words, 'times': times} where
        words is a list of the words typed and times is a list of lists of times
        spent by each player typing each word.

    >>> p0 = [5, 1, 3]
    >>> p1 = [4, 1, 6]
    >>> fastest_words({'words': ['Just', 'have', 'fun'], 'times': [p0, p1]})
    [['have', 'fun'], ['Just']]
    >>> p0  # input lists should not be mutated
    [5, 1, 3]
    >>> p1
    [4, 1, 6]
    """
    check_words_and_times(words_and_times)  # verify that the input is properly formed
    words, times = words_and_times['words'], words_and_times['times']
    player_indices = range(len(times))  # contains an *index* for each player
    word_indices = range(len(words))    # contains an *index* for each word
    # BEGIN PROBLEM 10
    "*** YOUR CODE HERE ***"
    times_transpose = []
    for j in word_indices:
        times_transpose_player = []
        for i in player_indices:
            times_transpose_player.append(times[i][j])
        times_transpose.append(times_transpose_player)
    fastest_player = []
    for word in word_indices:
        for player in player_indices:
            if times_transpose[word][player] == min(times_transpose[word]):
                fastest_player.append(player)
                break
    fastest_word = []
    used = [0] * len(words)
    for player in player_indices:
        word_of_player = []
        for word in word_indices:
            if fastest_player[word] == player and used[word] == 0:
                word_of_player.append(words[word])
                used[word] = 1
        fastest_word.append(word_of_player)
    return fastest_word
                

    # END PROBLEM 10


def check_words_and_times(words_and_times):
    """Check that words_and_times is a {'words': words, 'times': times} dictionary
    in which each element of times is a list of numbers the same length as words.
    """
    assert 'words' in words_and_times and 'times' in words_and_times and len(words_and_times) == 2
    words, times = words_and_times['words'], words_and_times['times']
    assert all([type(w) == str for w in words]), "words should be a list of strings"
    assert all([type(t) == list for t in times]), "times should be a list of lists"
    assert all([isinstance(i, (int, float)) for t in times for i in t]), "times lists should contain numbers"
    assert all([len(t) == len(words) for t in times]), "There should be one word per time."


def get_time(times, player_num, word_index):
    """Return the time it took player_num to type the word at word_index,
    given a list of lists of times returned by time_per_word."""
    num_players = len(times)
    num_words = len(times[0])
    assert word_index < len(times[0]), f"word_index {word_index} outside of 0 to {num_words-1}"
    assert player_num < len(times), f"player_num {player_num} outside of 0 to {num_players-1}"
    return times[player_num][word_index]


enable_multiplayer = True  # Change to True when you're ready to race.

##########################
# Command Line Interface #
##########################


def run_typing_test(topics):
    """Measure typing speed and accuracy on the command line."""
    paragraphs = lines_from_file("data/sample_paragraphs.txt")
    random.shuffle(paragraphs)
    select = lambda p: True
    if topics:
        select = about(topics)
    i = 0
    while True:
        source = pick(paragraphs, select, i)
        if not source:
            print("No more paragraphs about", topics, "are available.")
            return
        print("Type the following paragraph and then press enter/return.")
        print("If you only type part of it, you will be scored only on that part.\n")
        print(source)
        print()

        start = datetime.now()
        typed = input()
        if not typed:
            print("Goodbye.")
            return
        print()

        elapsed = (datetime.now() - start).total_seconds()
        print("Nice work!")
        print("Words per minute:", wpm(typed, elapsed))
        print("Accuracy:        ", accuracy(typed, source))

        print("\nPress enter/return for the next paragraph or type q to quit.")
        if input().strip() == "q":
            return
        i += 1


@main
def run(*args):
    """Read in the command-line argument and calls corresponding functions."""
    import argparse

    parser = argparse.ArgumentParser(description="Typing Test")
    parser.add_argument("topic", help="Topic word", nargs="*")
    parser.add_argument("-t", help="Run typing test", action="store_true")

    args = parser.parse_args()
    if args.t:
        run_typing_test(args.topic)