#!/usr/bin/python3
# -*- coding: UTF-8 -*-

""" text_to_music_folder_format 1.0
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

# Capitalize every word
text_str = ' '.join([word.capitalize() for word in text_str.split(' ')])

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
text_without_first_word = non_capitalized_words_regex.sub(
    lambda match: non_capitalized_words_dict[match.group(1)],
    text_without_first_word)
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
artist, album = text_str.split(" - ", 1)
if re.search(r".+_[0-9]{4}$", album):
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
