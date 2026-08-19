"""Progress tracking utilities using tqdm and rich."""

from rich.console import Console
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn, TimeElapsedColumn, TimeRemainingColumn
from tqdm import tqdm

console = Console()


class ProgressTracker:
    """Real-time progress tracking for long operations."""

    def __init__(self, description="Processing", total=None):
        self.description = description
        self.total = total
        self.progress = Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            TimeElapsedColumn(),
            TimeRemainingColumn(),
            console=console,
        )
        self.task_id = None

    def __enter__(self):
        self.progress.start()
        self.task_id = self.progress.add_task(self.description, total=self.total)
        return self

    def __exit__(self, *args):
        self.progress.stop()

    def advance(self, advance=1):
        if self.task_id is not None:
            self.progress.advance(self.task_id, advance)

    def update(self, completed, description=None):
        if self.task_id is not None:
            self.progress.update(self.task_id, completed=completed)
            if description:
                self.progress.update(self.task_id, description=description)


def tqdm_progress(iterable, desc="Processing", total=None, **kwargs):
    return tqdm(iterable, desc=desc, total=total,
                ncols=80, bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}]",
                **kwargs)
