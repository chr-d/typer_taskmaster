# typer_taskmaster

A small CLI to-do list app made as Python learning project.  
Taking my [taskmaster project](https://github.com/chr-d/taskmaster) and turning it into a CLI app with the help of the [typer](https://github.com/fastapi/typer) library.

## Features

- Load/save tasks from/to todolist.json
- See [Usage](#usage)

## Requirements

- Python 3.11+
- pip

## Installation

1. **Clone repository:**

   ```bash
   git clone https://github.com/chr-d/typer_taskmaster.git
   ```

2. **Create a virtual environment:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app:**

   ```bash
   python3 todolist.py
   ```

## Usage

```console
$ [OPTIONS] COMMAND [ARGS]...
```

**Options**:

- `--install-completion`: Install completion for the current shell.
- `--show-completion`: Show completion for the current shell, to copy it or customize the installation.
- `--help`: Show this message and exit.

**Commands**:

- `add`: Add task
- `list`: List tasks
- `edit`: Edit task
- `done`: Mark task done
- `undone`: Mark task undone
- `delete`: Delete task

### `add`

Add task

**Usage**:

```console
$ add [OPTIONS] TITLE
```

**Arguments**:

- `TITLE`: Task title [required]

**Options**:

- `--notes TEXT`: Task notes
- `--due-date TEXT`: Due date in format YYYY-MM-DD
- `--help`: Show this message and exit.

### `list`

List tasks

**Usage**:

```console
$ list [OPTIONS]
```

**Options**:

- `--filter [none|overdue|today|upcoming|no_due_date]`: Filter tasks [default: none]
- `--sort [none|due_asc|due_desc]`: Sort tasks [default: none]
- `--search TEXT`: Filter list by search term
- `--show-completed`: Include completed tasks
- `--help`: Show this message and exit.

### `edit`

Edit task

**Usage**:

```console
$ edit [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--title TEXT`: Task title
- `--notes TEXT`: Task notes
- `--due-date TEXT`: Due date in format YYYY-MM-DD
- `--help`: Show this message and exit.

### `done`

Mark task done

**Usage**:

```console
$ done [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--help`: Show this message and exit.

### `undone`

Mark task undone

**Usage**:

```console
$ undone [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--help`: Show this message and exit.

### `delete`

Delete task

**Usage**:

```console
$ delete [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--help`: Show this message and exit.
