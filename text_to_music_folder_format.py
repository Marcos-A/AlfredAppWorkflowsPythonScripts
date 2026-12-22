#!/usr/bin/python3
# -*- coding: UTF-8 -*-

""" text_to_music_folder_format 1.1
Alfred Workflow Python script that formats text as music folder
names following the pattern "Artist_Name - Album_Name_(year)"
"""

import json
import sys
import re

# Grab the query with the entered text
text_str = sys.argv[1]

# Replace undescores with spaces
text_str = text_str.replace("_", " ")

# Normalize every kind of dash to a plain hyphen-minus:
# hyphen (U+2010), non-breaking hyphen (U+2011), figure dash (U+2012),
# en dash (U+2013), em dash (U+2014), horizontal bar (U+2015),
# minus sign (U+2212), small em dash (U+FE58), small hyphen-minus (U+FE63)
# and fullwidth hyphen-minus (U+FF0D)
text_str = re.sub("[\u2010-\u2015\u2212\uFE58\uFE63\uFF0D]", "-", text_str)

# Add spaces before and after dashes separating artist and album
# Only one dash is the separator: the first one with a space on either side
# or, when there is none, the first one at all. Hyphens in names such as
# "Blink-182" or "A-ha" are left untouched.
spaced_dash = re.compile(r"\s*-\s+|\s+-\s*")
if spaced_dash.search(text_str):
    text_str = spaced_dash.sub(" - ", text_str, count=1)
else:
    text_str = text_str.replace("-", " - ", 1)

# Capitalize every word, and every part of a hyphenated word ("Jay-Z").
# Words typed in capitals ("MTV", "R&B", "AC/DC") are taken as acronyms and
# kept, unless the whole text was typed in capitals.
text_all_upper = text_str.isupper()


def capitalize_part(part):
    typed_as_acronym = (not text_all_upper and part.isupper()
                        and len(re.sub(r"[\W\d_]", "", part)) >= 2)
    return part if typed_as_acronym else part.capitalize()


text_str = ' '.join(['-'.join([capitalize_part(part) for part in word.split('-')])
                     for word in text_str.split(' ')])

# Write well-known acronyms in upper case even when typed in lower case.
# Add more here; avoid ones that are also common words ("US", "LA", "IT").
acronyms = [
            "BBC",
            "CD",
            "DJ",
            "DVD",
            "EP",
            "LP",
            "MC",
            "MTV",
            "NYC",
            "OST",
            "R&B",
            "TV",
            "UFO",
            "UK",
            "USA"
           ]
text_str = re.sub(r"(?<![\w'’])("
                  + "|".join(re.escape(acronym) for acronym in acronyms)
                  + r")(?![\w'’])",
                  lambda match: match.group(1).upper(), text_str,
                  flags=re.IGNORECASE)

# Write Roman numerals (I to XXXIX) in upper case, e.g. "Ii" -> "II".
# Limited to I, V and X so ordinary words such as "Mix" or "Civil" are kept.
text_str = re.sub(r"(?<![\w'’])(?=[ivx])(X{0,3}(?:IX|IV|V?I{0,3}))(?![\w'’])",
                  lambda match: match.group(1).upper(), text_str,
                  flags=re.IGNORECASE)

# Convert to lower case prepositions and conjunctions of four or fewer letters
non_capitalized_words_dict = {
                              "And": "and",
                              "As": "as",
                              "As If": "as if",
                              "As Long As": "as long as",
                              "At": "at",
                              "But": "but",
                              "By": "by",
                              "Down": "down",
                              "Even If": "even if",
                              "For": "for",
                              "From": "from",
                              "If": "if",
                              "If Only": "if only",
                              "In": "in",
                              "Into": "into",
                              "Like": "like",
                              "Near": "near",
                              "Nor": "nor",
                              "Now That": "now that",
                              "Of": "of",
                              "Off": "off",
                              "On": "on",
                              "On Top Of": "on top of",
                              "Once": "once",
                              "Onto": "onto",
                              "Or": "or",
                              "Out Of": "out of",
                              "Over": "over",
                              "Past": "past",
                              "So": "so",
                              "So That": "so that",
                              "Than": "than",
                              "That": "that",
                              "The": "the",
                              "Till": "till",
                              "To": "to",
                              "Up": "up",
                              "Upon": "upon",
                              "When": "when",
                              "With": "with",
                              "Yet": "yet"
                             }
text_first_word = text_str.split(" ")[0]
text_without_first_word = ' '.join(text_str.split(" ")[1:])
# Match only whole words, so words that merely start with (or contain) an
# expression, like "Andrew", "Theory" or "Intouchables", are left untouched.
# Longer expressions go first so "As Long As" wins over "As".
non_capitalized_words_regex = re.compile(
    r"(?<![\w'’])("
    + "|".join(re.escape(expression) for expression in
               sorted(non_capitalized_words_dict, key=len, reverse=True))
    + r")(?![\w'’])")
def lower_non_capitalized_word(match):
    """Lowercase the expression, unless it starts a hyphenated word: "Up-Tempo"
    stays as it is, while "Rock-And-Roll" becomes "Rock-and-Roll"."""
    text = match.string
    starts_hyphenated_word = (text[match.end():match.end() + 1] == "-"
                              and text[match.start() - 1:match.start()] != "-")
    if starts_hyphenated_word:
        return match.group(1)
    return non_capitalized_words_dict[match.group(1)]


text_without_first_word = non_capitalized_words_regex.sub(
    lower_non_capitalized_word, text_without_first_word)
text_str = text_first_word + " " + text_without_first_word

# Replace spaces with undescores
text_str = text_str.replace(" ", "_")

# Replace slashes with ampersands
text_str = text_str.replace("/", "&")

# Format the dash separating the artist and the album
# Prefer a spaced dash ("_-_" at this point); only when there is none, use
# a dash written between two letters or digits, such as "Artist-Album".
# Replace only the first one, so hyphens inside names (e.g. "A-ha") survive.
if "_-_" in text_str:
    text_str = text_str.replace("_-_", " - ", 1)
else:
    text_str = re.sub(r"(?<=[A-Za-zÀ-ÖØ-öø-ÿ0-9])-(?=[A-Za-zÀ-ÖØ-öø-ÿ0-9])",
                      " - ", text_str, count=1)

# Capitalize the first word of the album
album = text_str.split(" - ")[1]
album = album[0].upper() + album[1:]
text_str = text_str.split(" - ")[0] + " - " + album

# Format the year of release
# Wrap a trailing four-digit year in parentheses whatever the album name
# contains (dashes, digits, symbols...), as long as the album is not just
# the year itself
# When the album ends with an edition term just before the year, the term
# goes inside the parentheses with it: "Album_(live,_2001)". Spelling below
# (lower case but for acronyms and proper adjectives) is the one written out,
# whatever the case of the input.
special_terms = [
                 "anniversary edition",
                 "bonus tracks",
                 "bonus tracks edition",
                 "box set",
                 "collaboration",
                 "compilation",
                 "deluxe edition",
                 "demo",
                 "EP",
                 "expanded edition",
                 "Japanese edition",
                 "limited edition",
                 "live",
                 "LP",
                 "remaster",
                 "remastered",
                 "remixes",
                 "reissue",
                 "single",
                 "special edition",
                 "split",
                 "split EP"
                ]
special_terms_dict = {term.lower(): term for term in special_terms}
# Longer terms go first so "Split EP" wins over "EP". The term may already
# be in parentheses or after a dash, and the year may already be formatted:
# "Album Live 2001", "Album (Live) 2001", "Album - Live 2001",
# "Album (Live, 2001)". An ordinal is kept too: "(20th_Anniversary_Edition,_2016)".
special_term_regex = re.compile(
    r"^(.+?)(?:_-)?_\(?([0-9]+(?:st|nd|rd|th)_)?("
    + "|".join(re.escape(term).replace(r"\ ", "_") for term in
               sorted(special_terms, key=len, reverse=True))
    + r")\)?,?_\(?([0-9]{4})\)?$",
    re.IGNORECASE)

artist, album = text_str.split(" - ", 1)
special_term_match = special_term_regex.search(album)
if special_term_match:
    album_name, ordinal, term, year = special_term_match.groups()
    term = special_terms_dict[term.replace("_", " ").lower()]
    album = (album_name + "_(" + (ordinal or "").lower()
             + term.replace(" ", "_") + ",_" + year + ")")
elif re.search(r".+_[0-9]{4}$", album):
    album = re.sub(r"([0-9]{4})$", r"(\1)", album)
text_str = artist + " - " + album

# Alfred's JSON expected result
text_str_json = {"items":
                        [
                            {
                             "type": "file",
                             "title": text_str,
                             "subtitle": "Copied to clipboard",
                             "arg": text_str
                            }
                        ]
                      }

# Convert the JSON scheme to string
text_str_json_string = json.dumps(text_str_json)

# Pass the resulting JSON string to Alfred
print(text_str_json_string)
