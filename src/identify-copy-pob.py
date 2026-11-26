# Copies each Brazilian Portuguese text subtitle and PGS image subtitle from _subs to its movie folder, where the media server loads it. Skips subtitles already copied.

# ------------------------------------------------------------------------------
# Libraries
# ------------------------------------------------------------------------------
import argparse
import shutil

from shared.console import Action, Batch
from shared.files import SubtitleFormat, find_subtitles, move_replacing
from shared.subtitles import LANGUAGE_TRANSLATION

# ------------------------------------------------------------------------------
# Constants
# ------------------------------------------------------------------------------
FORMATS = (SubtitleFormat.TEXT, SubtitleFormat.PGS)

# ------------------------------------------------------------------------------
# Args
# ------------------------------------------------------------------------------
def create_parser() -> argparse.ArgumentParser:
    return argparse.ArgumentParser(description="Copies each Brazilian Portuguese text subtitle and PGS image subtitle from _subs to its movie folder.")

# ------------------------------------------------------------------------------
# Execution
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    subtitles = find_subtitles(create_parser(), formats=FORMATS, languages=(LANGUAGE_TRANSLATION,))

    with Batch() as batch:
        for subtitle in batch.walk(subtitles):
            with batch.attempt(subtitle.path):
                # skip subtitles already copied
                output = subtitle.movie_dir / subtitle.name
                if output.exists():
                    Action.EXISTS.log(output.name)
                    continue

                # copy
                output_part = output.with_name(f"{output.name}.part")
                try:
                    shutil.copy2(subtitle.path, output_part)
                    move_replacing(output_part, output)
                finally:
                    output_part.unlink(missing_ok=True)
                Action.COPY.log(output.name)
