import os
import glob
import re


def count_chinese_characters(text):
    """
    Count the number of Chinese characters in a string.
    This includes CJK Unified Ideographs.
    """
    # Pattern for CJK Unified Ideographs: \u4e00-\u9fff
    chinese_chars = re.findall(r"[\u4e00-\u9fff]", text)
    return len(chinese_chars)


def combine_episode(episode_prefix, input_dir="Output", output_dir="Completed_EP"):
    """
    Combine all scene files for an episode into a single file.

    Args:
        episode_prefix: The episode prefix (e.g., "ep1")
        input_dir: Directory containing the scene files (default: "Output")
        output_dir: Directory where the combined file will be saved (default: "Completed_EP")
    """
    # Ensure output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Get all files matching the episode prefix pattern
    pattern = os.path.join(input_dir, f"{episode_prefix}s*.txt")
    scene_files = glob.glob(pattern)

    if not scene_files:
        print(f"No files found matching pattern: {pattern}")
        return

    # Sort files by scene number (ep1s1, ep1s2, ep1s3, etc.)
    def extract_scene_number(filepath):
        filename = os.path.basename(filepath)
        match = re.search(rf"{re.escape(episode_prefix)}s(\d+)", filename)
        return int(match.group(1)) if match else 0

    scene_files.sort(key=extract_scene_number)

    print(f"Found {len(scene_files)} scene files in '{input_dir}':")
    for f in scene_files:
        print(f"  - {os.path.basename(f)}")

    # Create separator line (using "=" characters)
    separator = "=" * 70

    # Combine files
    output_file = os.path.join(output_dir, f"{episode_prefix}.txt")
    combined_content = []

    for i, scene_file in enumerate(scene_files):
        with open(scene_file, "r", encoding="utf-8") as f:
            content = f.read().strip()
            content = content.replace("*", "")
            content = content.replace(")", "」")
            content = content.replace("(", "「")

            # Add separator before each scene (except the first one)
            if i > 0:
                combined_content.append(separator)
                combined_content.append("")  # Empty line after separator

            combined_content.append(content)

            # Add empty line after content (except the last one)
            if i < len(scene_files) - 1:
                combined_content.append("")

    # Write combined content to output file
    final_text = "\n".join(combined_content)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(final_text)

    # Count Chinese characters
    char_count = count_chinese_characters(final_text)

    print(f"\nSuccessfully combined {len(scene_files)} scenes into: {output_file}")
    print(f"Total Chinese characters: {char_count}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python combine_episodes.py <episode_prefix>")
        print("Example: python combine_episodes.py ep1")
        sys.exit(1)

    episode_prefix = sys.argv[1]
    combine_episode(episode_prefix)
