<h1 align="center">Alfred Workflow Python Scripts</h1>

<p align="center">Python 3 scripts for Alfred workflows that transform, count and format text on macOS.</p>

<p align="center">
  <a href="#scripts">Scripts</a> &nbsp;·&nbsp;
  <a href="#requirements">Requirements</a> &nbsp;·&nbsp;
  <a href="#setting-up-a-workflow">Setup</a> &nbsp;·&nbsp;
  <a href="#music-folder-names">Music folder names</a> &nbsp;·&nbsp;
  <a href="#license">License</a>
</p>

---

Type a keyword in [Alfred](https://www.alfredapp.com/), paste or write some text, and get it back transformed, ready to copy to the clipboard. Each script is a self-contained Alfred Script Filter: it takes the text as an argument and returns one result in Alfred's JSON format.

## Features

- **One job each.** Every script does a single text transformation, so you can bind each one to its own keyword.
- **No dependencies.** Only the Python standard library is used; nothing to install with `pip`.
- **Copy and go.** Results are offered as Alfred items, ready to send to the clipboard.

## Scripts

| Script | What it does | Example |
|---|---|---|
| [`text_to_lower_case.py`](text_to_lower_case.py) | Converts text to lower case. | `Hello World` → `hello world` |
| [`text_to_upper_case.py`](text_to_upper_case.py) | Converts text to upper case. | `Hello World` → `HELLO WORLD` |
| [`text_to_title_case.py`](text_to_title_case.py) | Capitalizes every word separated by spaces. | `the dark side of the moon` → `The Dark Side Of The Moon` |
| [`space_to_underscore_replacer.py`](space_to_underscore_replacer.py) | Joins all lines into one and replaces spaces with underscores. | `my new file` → `my_new_file` |
| [`char_word_sentence_paragraph_counter.py`](char_word_sentence_paragraph_counter.py) | Counts characters, words, sentences and paragraphs. | `Hi there. How are you?` → `22 characters · 5 words · 2 sentences · 1 paragraph` |
| [`text_to_music_folder_format.py`](text_to_music_folder_format.py) | Formats text as a music folder name: `Artist - Album_(year)`. | `andrew bird – theory of everything 2001` → `Andrew_Bird - Theory_of_Everything_(2001)` |

The counter treats `.`, `?` and `!` as sentence endings (a last sentence without one still counts) and line breaks as paragraph breaks.

## Requirements

- [Alfred](https://www.alfredapp.com/) with the Powerpack, which is needed for workflows.
- Python 3. macOS doesn't include it out of the box: running `python3` in Terminal offers to install the Command Line Tools, which include it. Homebrew's `python` works too.

## Get the source

```sh
git clone https://github.com/Marcos-A/AlfredAppWorkflowsPythonScripts.git
```

## Setting up a workflow

Repeat these steps for each script you want to use:

1. In Alfred Preferences, open **Workflows**, click **+** and choose **Blank Workflow**. Give it a name.
2. Right-click the canvas and add **Inputs › Script Filter**:
   - **Keyword:** whatever you want to type, for example `lower` or `music`.
   - **Argument:** *Argument Required*, with *with space* checked.
   - **Language:** `/bin/bash`, with input *as argv*.
   - **Script:** `python3 /path/to/AlfredAppWorkflowsPythonScripts/text_to_lower_case.py "$1"`, using the script and folder you chose.
3. Right-click the canvas again and add **Outputs › Copy to Clipboard**, leaving its text as `{query}`.
4. Connect the Script Filter to Copy to Clipboard.

Now type the keyword followed by your text in Alfred, and press <kbd>Enter</kbd> on the result to copy it.

## Music folder names

`text_to_music_folder_format.py` turns loosely written album names into consistent folder names, following the pattern `Artist_Name - Album_Name_(year)`.

| Input | Output |
|---|---|
| `the beatles — abbey road 1969` | `The_Beatles - Abbey_Road_(1969)` |
| `jay-z - the blueprint 2001` | `Jay-Z - The_Blueprint_(2001)` |
| `guns n roses - use your illusion ii 1991` | `Guns_N_Roses - Use_Your_Illusion_II_(1991)` |
| `nirvana - mtv unplugged in new york live 1994` | `Nirvana - MTV_Unplugged_in_New_York_(live,_1994)` |
| `foo & baz - songs split ep 2003` | `Foo_&_Baz - Songs_(split_EP,_2003)` |
| `foo - bar 20th anniversary edition 2016` | `Foo - Bar_(20th_anniversary_edition,_2016)` |

What it takes care of:

- **Separator.** The first spaced dash separates artist and album; any kind of dash works (hyphen, en dash, em dash, minus sign…). Hyphens inside names such as `Blink-182` or `A-ha` are kept.
- **Capitalization.** Every word is capitalized, including each part of a hyphenated word (`T-Rex`). Short prepositions, conjunctions and articles (`of`, `and`, `the`, `as long as`…) are written in lower case, except at the start of the artist or album name.
- **Acronyms and numerals.** Words typed in capitals (`MTV`, `R&B`) are kept, and well-known acronyms such as `DJ`, `EP`, `LP` or `MTV` are written in capitals even when typed in lower case. Roman numerals from I to XXXIX are written in capitals.
- **Year.** A four-digit year at the end goes in parentheses.
- **Edition terms.** When the album ends with a term such as `live`, `EP`, `LP`, `single`, `split`, `split EP`, `remixes`, `reissue`, `remaster(ed)`, `bonus tracks (edition)`, `special edition`, `Japanese edition`, `deluxe edition` or `box set` just before the year, the term goes inside the parentheses with it.
- **Symbols.** Slashes become ampersands (`AC/DC` → `AC&DC`), since slashes cannot be used in folder names.

The lists of small words, acronyms and edition terms are at the top of each step in the script, so they are easy to extend.

## License

[MIT](LICENSE) © Marcos Alcocer-Gil
