# todolist.py

**Usage**:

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
- `mark-done`: Mark task done
- `mark-undone`: Mark task undone
- `delete`: Delete task

## `add`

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

## `list`

List tasks

**Usage**:

```console
$ list [OPTIONS]
```

**Options**:

- `--filter INTEGER`: Filter: 1=None 2=Overdue 3=Today 4=Upcoming 5=No due date [default: 1]
- `--sort INTEGER`: Sort: 1=Due date asc 2=Due date desc 3=None [default: 3]
- `--search TEXT`: Filter list by search term
- `--help`: Show this message and exit.

## `edit`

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

## `mark-done`

Mark task done

**Usage**:

```console
$ mark-done [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--help`: Show this message and exit.

## `mark-undone`

Mark task undone

**Usage**:

```console
$ mark-undone [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--help`: Show this message and exit.

## `delete`

Delete task

**Usage**:

```console
$ delete [OPTIONS] TASK_ID
```

**Arguments**:

- `TASK_ID`: ID of the task [required]

**Options**:

- `--help`: Show this message and exit.
