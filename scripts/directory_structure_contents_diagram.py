import os
import argparse
from datetime import datetime


def generate_directory_tree(
    start_path,
    output_file,
    max_depth=None,
    show_files=True,
    exclude_dirs=None,
    exclude_exts=None,
):
    """
    Generate a visual tree representation of the directory structure.

    Args:
        start_path (str): The directory path to start from
        output_file (str): The file to write the tree to
        max_depth (int, optional): Maximum depth to traverse
        show_files (bool): Whether to include files in the output
        exclude_dirs (list): List of directory names to exclude
        exclude_exts (list): List of file extensions to exclude
    """
    if exclude_dirs is None:
        exclude_dirs = []
    if exclude_exts is None:
        exclude_exts = []

    # Normalize and get absolute path
    start_path = os.path.abspath(start_path)

    # Create/open output file
    with open(output_file, "w", encoding="utf-8") as f:
        # Write header
        f.write(f"Directory Structure for: {start_path}\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        if exclude_dirs:
            f.write(f"Excluded directories: {', '.join(exclude_dirs)}\n")
        if exclude_exts:
            f.write(f"Excluded file extensions: {', '.join(exclude_exts)}\n")
        if max_depth is not None:
            f.write(f"Maximum depth: {max_depth}\n")
        f.write("\n")

        # Get the relative starting directory name
        base_name = os.path.basename(start_path)
        f.write(f"{base_name}/\n")

        # Call recursive function to build the tree
        _generate_tree(
            start_path, "", f, 0, max_depth, show_files, exclude_dirs, exclude_exts
        )


def _generate_tree(
    directory,
    prefix,
    file_obj,
    depth,
    max_depth,
    show_files,
    exclude_dirs,
    exclude_exts,
):
    """Recursive helper function to build the directory tree."""
    # Check if we've reached the maximum depth
    if max_depth is not None and depth >= max_depth:
        return

    # Get all items in the directory
    try:
        items = os.listdir(directory)
    except PermissionError:
        file_obj.write(f"{prefix}└── [Permission Denied]\n")
        return
    except Exception as e:
        file_obj.write(f"{prefix}└── [Error: {str(e)}]\n")
        return

    # Sort items: directories first, then files
    dirs = []
    files = []

    for item in items:
        # Skip excluded directories
        if item in exclude_dirs:
            continue

        full_path = os.path.join(directory, item)

        if os.path.isdir(full_path):
            dirs.append(item)
        elif show_files:
            # Skip excluded file extensions
            _, ext = os.path.splitext(item)
            if ext.lower() in exclude_exts:
                continue
            files.append(item)

    # Sort directories and files alphabetically
    dirs.sort()
    files.sort()

    # Combine sorted directories and files
    items = dirs + files

    # Process each item
    for i, item in enumerate(items):
        full_path = os.path.join(directory, item)
        is_last_item = i == len(items) - 1

        # Choose the appropriate prefix characters
        if is_last_item:
            item_prefix = prefix + "└── "
            next_prefix = prefix + "    "
        else:
            item_prefix = prefix + "├── "
            next_prefix = prefix + "│   "

        # Write the item
        if os.path.isdir(full_path):
            file_obj.write(f"{item_prefix}{item}/\n")
            _generate_tree(
                full_path,
                next_prefix,
                file_obj,
                depth + 1,
                max_depth,
                show_files,
                exclude_dirs,
                exclude_exts,
            )
        else:
            # Get file size for display
            try:
                size = os.path.getsize(full_path)
                if size < 1024:
                    size_str = f"{size} B"
                elif size < 1024 * 1024:
                    size_str = f"{size/1024:.1f} KB"
                elif size < 1024 * 1024 * 1024:
                    size_str = f"{size/(1024*1024):.1f} MB"
                else:
                    size_str = f"{size/(1024*1024*1024):.1f} GB"
                file_obj.write(f"{item_prefix}{item} ({size_str})\n")
            except:
                file_obj.write(f"{item_prefix}{item}\n")


def generate_directory_summary(
    start_path, output_file, max_depth=None, exclude_dirs=None, exclude_exts=None
):
    """
    Generate a summary of the directory structure with statistics.

    Args:
        start_path (str): The directory path to start from
        output_file (str): The file to write the summary to
        max_depth (int, optional): Maximum depth to traverse
        exclude_dirs (list): List of directory names to exclude
        exclude_exts (list): List of file extensions to exclude
    """
    if exclude_dirs is None:
        exclude_dirs = []
    if exclude_exts is None:
        exclude_exts = []

    # Normalize and get absolute path
    start_path = os.path.abspath(start_path)

    # Stats
    total_dirs = 0
    total_files = 0
    total_size = 0
    extension_counts = {}
    largest_files = []

    # Traverse the directory
    for root, dirs, files in os.walk(start_path):
        # Calculate current depth
        rel_path = os.path.relpath(root, start_path)
        depth = 0 if rel_path == "." else rel_path.count(os.sep) + 1

        # Check max depth
        if max_depth is not None and depth > max_depth:
            dirs[:] = []  # Clear dirs to prevent further recursion
            continue

        # Filter out excluded directories
        dirs[:] = [d for d in dirs if d not in exclude_dirs]

        # Count directories
        total_dirs += len(dirs)

        # Process files
        for file in files:
            # Get file extension
            _, ext = os.path.splitext(file)
            ext = ext.lower()

            # Skip excluded extensions
            if ext in exclude_exts:
                continue

            # Count file extensions
            extension_counts[ext] = extension_counts.get(ext, 0) + 1

            # Get file path
            file_path = os.path.join(root, file)

            try:
                # Get file size
                file_size = os.path.getsize(file_path)
                total_size += file_size
                total_files += 1

                # Track largest files
                largest_files.append((file_path, file_size))
                largest_files.sort(key=lambda x: x[1], reverse=True)
                largest_files = largest_files[:10]  # Keep only top 10
            except:
                pass

    # Write the summary report
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Directory Summary for: {start_path}\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        f.write("OVERVIEW\n")
        f.write("========\n")
        f.write(f"Total Directories: {total_dirs}\n")
        f.write(f"Total Files: {total_files}\n")

        # Format total size
        if total_size < 1024:
            size_str = f"{total_size} B"
        elif total_size < 1024 * 1024:
            size_str = f"{total_size/1024:.1f} KB"
        elif total_size < 1024 * 1024 * 1024:
            size_str = f"{total_size/(1024*1024):.1f} MB"
        else:
            size_str = f"{total_size/(1024*1024*1024):.1f} GB"

        f.write(f"Total Size: {size_str}\n\n")

        f.write("FILE TYPES\n")
        f.write("==========\n")

        # Sort extensions by count
        sorted_exts = sorted(extension_counts.items(), key=lambda x: x[1], reverse=True)

        for ext, count in sorted_exts:
            percentage = (count / total_files) * 100 if total_files > 0 else 0
            ext_name = ext if ext else "[no extension]"
            f.write(f"{ext_name}: {count} files ({percentage:.1f}%)\n")

        f.write("\nLARGEST FILES\n")
        f.write("=============\n")

        for i, (file_path, size) in enumerate(largest_files, 1):
            # Format size
            if size < 1024:
                size_str = f"{size} B"
            elif size < 1024 * 1024:
                size_str = f"{size/1024:.1f} KB"
            elif size < 1024 * 1024 * 1024:
                size_str = f"{size/(1024*1024):.1f} MB"
            else:
                size_str = f"{size/(1024*1024*1024):.1f} GB"

            rel_path = os.path.relpath(file_path, start_path)
            f.write(f"{i}. {rel_path} ({size_str})\n")


def main():
    """Main function to parse arguments and run the program."""
    parser = argparse.ArgumentParser(
        description="Generate a directory structure tree visualization"
    )
    parser.add_argument("directory", help="The directory to map")
    parser.add_argument(
        "-o", "--output", default="directory_tree.txt", help="Output file name"
    )
    parser.add_argument(
        "-s", "--summary", default="directory_summary.txt", help="Summary file name"
    )
    parser.add_argument("-d", "--depth", type=int, help="Maximum depth to traverse")
    parser.add_argument(
        "--no-files", action="store_true", help="Exclude files from the tree"
    )
    parser.add_argument(
        "--exclude-dirs", nargs="+", default=[], help="Directory names to exclude"
    )
    parser.add_argument(
        "--exclude-exts",
        nargs="+",
        default=[],
        help="File extensions to exclude (include the dot, e.g. .exe)",
    )

    args = parser.parse_args()

    # Ensure directory exists
    if not os.path.isdir(args.directory):
        print(f"Error: Directory '{args.directory}' does not exist")
        return

    # Generate tree
    generate_directory_tree(
        args.directory,
        args.output,
        max_depth=args.depth,
        show_files=not args.no_files,
        exclude_dirs=args.exclude_dirs,
        exclude_exts=args.exclude_exts,
    )
    print(f"Directory tree written to: {args.output}")

    # Generate summary
    generate_directory_summary(
        args.directory,
        args.summary,
        max_depth=args.depth,
        exclude_dirs=args.exclude_dirs,
        exclude_exts=args.exclude_exts,
    )
    print(f"Directory summary written to: {args.summary}")


if __name__ == "__main__":
    main()
