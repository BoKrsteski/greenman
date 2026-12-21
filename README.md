<p align="center">
  <img src="greenman_GUI/data/icons/greenman.png" width="120" alt="Greenman">
</p>

<h1 align="center">Greenman</h1>

<p align="center">
  Have you ever had a directory full of random, unorganized stuff? No more!<br><br>
  <b>Introducing Greenman</b>! the ultimate directory organization tool.
</p>

<p align="center"><a href="https://discord.gg/htBDSKmKeC">Check out our discord!</a></p>
<p align="center"><a href="https://youtu.be/onVKqQXtM1Y?si=xcqly-cZ1j3rcu2N">Watch the tutorial!</a></p>

---

## Disclaimer

<a href="https://by-human.net/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://by-human.net/transparent-light.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://by-human.net/transparent-dark.svg">
  <img height="96" align="center" alt="Made by humand, not by gen AI badge" src="https://by-human.net/transparent-light.svg">
</picture>
</a>
<p align="center">Greenman is made by <strong>Humans</strong>, and not by a generative AI.</p>

---

## Versions

<h3>Greenman CLI <img src="greenman_GUI/data/icons/CLIgreenman.png" width="48" align="absmiddle" alt="CLI"></h3>  

<h4>IMPORTANT: Greenman CLI requires python3 on your computer!</h4>

Greenman's initial version was a CLI application that could be run anywhere by being implemented into the unix PATH. It is still up to date and just as good, if not faster due to its lightweightness than any other versions.

You can download it from the [releases tab](https://github.com/BoKrsteski/greenman/releases) or the `greenman_for_cli` folder in the `main` branch.

<h3>Greenman GUI <img src="greenman_GUI/data/icons/GUIgreenman.png" width="48" align="absmiddle" alt="GUI"></h3>

<p><b>In development now. Coming soon!</b></p>   

---

## How to install

either [watch the tutorial](https://youtu.be/onVKqQXtM1Y?si=xcqly-cZ1j3rcu2N) or read this description:


You can directly download all files for the CLI version in the [releases tab](https://github.com/BoKrsteski/greenman/releases). Or you can only get the files you need from the folder in the source code. The readme will contain further instructions.

The GUI version will also be available in the **releases** tab as an executable.

---

##  <img src="greenman_GUI/data/icons/CLIgreenman.png" width="48" align="absmiddle" alt="CLI"> Greenman CLI Commands

> **NOTE:** order of arguments does not matter!

### `help`

**Use case:**

`help` is used to get help with certain commands or with greenman in general.

**Arguments:**

`command` — `help` only takes one argument, so just type `help` followed by the command you want help with. Type `help list` to see a list of commands.

**Examples:**

receive general help
```
greenman help
```

---

view the list of help entries
```
greenman help list
```

---

view a help entry
```
greenman help (entry name)
```

---

### `organize` / `o`

**Use case:**
`o` is one of the core functions of Greenman. It organizes any linked directory by your preferred criteria.

**Arguments:**

| Flag | Description |
|------|-------------|
| `-p` / `--path` | Path to the directory to organize. Default: current. |
| `-o` / `--only` | Filter files by extensions. Default: all. |
| `—-onedir` | organizes all files into one directory. |
| `-k` / `—-keyword` | only organizes files with names that INCLUDE the passed keyword. |
| `-n` / `—-name` |  only organizes files with names EQUAL the passed name. |

**Examples:**


organizes all files in the downloads directory

```
greenman o -p ~/Downloads
```

---

only organizes debian packages in your downloads

```
greenman o -p ~/Downloads -o .deb
```

---

organizes all files in the current directory 


```
greenman o
```

---

### `unwrap` / `u`

**Use case:**
`u` is the direct counterpart to `o`. It unwraps any directories in the linked directory to extract all files back into the target.

**Arguments:**

| Flag | Description |
|------|-------------|
| `-p` / `--path` | Path to the directory to unwrap. Default: current. |
| `-o` / `--only` | Filter by extensions. Default: all. |
| `-d` / `--deep` | Recursively unwrap nested directories. |
| `-K` / `--known` | Only unwrap directories Greenman recognizes. |
| `-D` / `--onlydir` | Filter for specific directory names. |
|`-k` / `—-keyword` | only unwraps files with names that INCLUDE the passed keyword. |
| `-n` / `—-name` |  only unwraps files with names EQUAL the passed name. |

**Examples:**

unwrap all nested contents into current dir

```
greenman u -d
```

---

only unwrap directories created/known to greenman

```
greenman u -K
```

---

only unwrap "coolstuff"

```
greenman u -D coolstuff 
```

---

### `knownlist` / `klist` / `kl`

**Use case:**
`kl` displays all extensions and dirnames known to greenman. Useful if you want to see what `greenman u -k` includes.

**Arguments:**
| Flag | Description |
|------|-------------|
| `-s` / `--simple` | show a simpler view of the knownlist |
| `-c` / `--check` | check your current directory for any knownlist compatible children dirs|

**Example:**

display the knownlist

```
greenman kl
```

---

display a simple view of the knownlist 

```
greenman kl -s
```

---

check the current dir for compatible children

```
greenman kl -c
```

---

### `version` / `ver` / `v`

**Use case:**
displays greenman's current version.

**Arguments:**

None :)

**Example:**

display the current version

```
greenman v
```
---


### `preference` / `pref` / `prefs`

**Use case:**

displays and modifies preferences, which are settings dictating how greenman operates

**Arguments:**

| Flag | Description |
|------|-------------|
| `-l` / `list` | lists all current preferences and their values. You can also just use `prefs` without any further arguments to view the list |
| `name` + `value` | set a pref (referred to with `name`) to the provided `value` (must be the correct variable-type!)|
| `default` / `defaults` / `def` / `defs` / `reset` | Reset all prefs to default values|

**Example:**

list all preferences

```
greenman pref list
```

or just


```
greenman pref

```

---

set the `amountwarning` preference to False


```
greenman pref amountwarning False
```

---

reset all prefs to default values

```
greenman pref default
```

---

