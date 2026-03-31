#!/usr/bin/env python3
"""
Complete Standalone File Manager Toolkit
Just double-click this file to run - no setup required!

Consolidates all your file management scripts into one easy-to-use GUI.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import re
import shutil
from pathlib import Path
import threading
from datetime import datetime
import sys

class FileManagerGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("File Manager Toolkit - All-in-One")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Style configuration
        self.setup_styles()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create all tabs
        self.create_rename_tab()
        self.create_directory_tab()
        self.create_list_files_tab()
        self.create_key_value_tab()
        self.create_sku_mapping_tab()
        
        # Status bar
        self.create_status_bar()
        
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Arial', 12, 'bold'), foreground='#2c3e50')
        style.configure('Header.TLabel', font=('Arial', 10, 'bold'), foreground='#34495e')
        style.configure('Success.TLabel', foreground='#27ae60')
        style.configure('Error.TLabel', foreground='#e74c3c')
        
    def create_rename_tab(self):
        """Create the file renaming tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📝 Rename Files")
        
        # Main container
        main_frame = ttk.Frame(frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = ttk.Label(main_frame, text="File Renaming Operations", style='Title.TLabel')
        title.pack(pady=(0, 20))
        
        # Input frame (left side)
        input_frame = ttk.LabelFrame(main_frame, text="Configuration", padding=10)
        input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Operation type
        ttk.Label(input_frame, text="Operation Type:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.rename_operation = ttk.Combobox(input_frame, values=["Remove Prefix", "Remove Suffix", "Clean Special Characters"], state="readonly")
        self.rename_operation.pack(fill=tk.X, pady=(0, 10))
        self.rename_operation.set("Remove Prefix")
        
        # Text to remove
        ttk.Label(input_frame, text="Text to Remove:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.rename_text = tk.StringVar(value="transformed_")
        ttk.Entry(input_frame, textvariable=self.rename_text).pack(fill=tk.X, pady=(0, 10))
        
        # File extension
        ttk.Label(input_frame, text="File Extension:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.rename_extension = tk.StringVar(value="html")
        ttk.Entry(input_frame, textvariable=self.rename_extension).pack(fill=tk.X, pady=(0, 10))
        
        # Directory selection
        ttk.Label(input_frame, text="Directory:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        dir_frame = ttk.Frame(input_frame)
        dir_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.rename_directory = tk.StringVar(value="./body_en")
        ttk.Entry(dir_frame, textvariable=self.rename_directory).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(dir_frame, text="Browse", command=lambda: self.browse_directory(self.rename_directory)).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Preview Changes", command=self.preview_rename).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Execute Rename", command=self.execute_rename, style='Accent.TButton').pack(side=tk.LEFT)
        
        # Preview frame (right side)
        preview_frame = ttk.LabelFrame(main_frame, text="Preview", padding=10)
        preview_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.rename_preview = scrolledtext.ScrolledText(preview_frame, height=25, width=50, wrap=tk.WORD)
        self.rename_preview.pack(fill=tk.BOTH, expand=True)
        
    def create_directory_tab(self):
        """Create the directory tree tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🌳 Directory Tree")
        
        # Main container
        main_frame = ttk.Frame(frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = ttk.Label(main_frame, text="Directory Structure Generator", style='Title.TLabel')
        title.pack(pady=(0, 20))
        
        # Input frame (left side)
        input_frame = ttk.LabelFrame(main_frame, text="Configuration", padding=10)
        input_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Start path
        ttk.Label(input_frame, text="Start Path:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        path_frame = ttk.Frame(input_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.tree_path = tk.StringVar(value=".")
        ttk.Entry(path_frame, textvariable=self.tree_path, width=30).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(path_frame, text="Browse", command=lambda: self.browse_directory(self.tree_path)).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Max depth
        ttk.Label(input_frame, text="Max Depth:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.tree_depth = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.tree_depth, width=30).pack(fill=tk.X, pady=(0, 10))
        
        # Options
        self.tree_show_files = tk.BooleanVar(value=True)
        ttk.Checkbutton(input_frame, text="Include Files", variable=self.tree_show_files).pack(anchor=tk.W, pady=(0, 10))
        
        # Exclude directories
        ttk.Label(input_frame, text="Exclude Directories:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.tree_exclude_dirs = tk.StringVar(value=".git, __pycache__")
        ttk.Entry(input_frame, textvariable=self.tree_exclude_dirs, width=30).pack(fill=tk.X, pady=(0, 10))
        
        # Exclude extensions
        ttk.Label(input_frame, text="Exclude Extensions:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.tree_exclude_exts = tk.StringVar(value=".pyc, .log")
        ttk.Entry(input_frame, textvariable=self.tree_exclude_exts, width=30).pack(fill=tk.X, pady=(0, 10))
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Generate Tree", command=self.generate_tree).pack(fill=tk.X, pady=(0, 5))
        ttk.Button(button_frame, text="Save to File", command=self.save_tree).pack(fill=tk.X)
        
        # Output frame (right side)
        output_frame = ttk.LabelFrame(main_frame, text="Directory Tree", padding=10)
        output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.tree_output = scrolledtext.ScrolledText(output_frame, wrap=tk.NONE, font=('Courier New', 9))
        self.tree_output.pack(fill=tk.BOTH, expand=True)
        
    def create_list_files_tab(self):
        """Create the list files tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="📋 List Files")
        
        # Main container
        main_frame = ttk.Frame(frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = ttk.Label(main_frame, text="File Listing Tool", style='Title.TLabel')
        title.pack(pady=(0, 20))
        
        # Input frame (left side)
        input_frame = ttk.LabelFrame(main_frame, text="Configuration", padding=10)
        input_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Directory path
        ttk.Label(input_frame, text="Directory Path:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        path_frame = ttk.Frame(input_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.list_path = tk.StringVar(value="./garmin")
        ttk.Entry(path_frame, textvariable=self.list_path, width=30).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(path_frame, text="Browse", command=lambda: self.browse_directory(self.list_path)).pack(side=tk.RIGHT, padx=(5, 0))
        
        # File type
        ttk.Label(input_frame, text="File Type:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.list_type = ttk.Combobox(input_frame, values=["Folders Only", "HTML Files", "All Files", "Custom Extension"], state="readonly", width=27)
        self.list_type.pack(pady=(0, 10))
        self.list_type.set("Folders Only")
        self.list_type.bind('<<ComboboxSelected>>', self.on_list_type_change)
        
        # Custom extension (initially hidden)
        self.custom_ext_frame = ttk.Frame(input_frame)
        ttk.Label(self.custom_ext_frame, text="Custom Extension:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.list_custom_ext = tk.StringVar(value="txt")
        ttk.Entry(self.custom_ext_frame, textvariable=self.list_custom_ext, width=30).pack(pady=(0, 10))
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="List Files", command=self.list_files).pack(fill=tk.X, pady=(0, 5))
        ttk.Button(button_frame, text="Save to File", command=self.save_file_list).pack(fill=tk.X)
        
        # Output frame (right side)
        output_frame = ttk.LabelFrame(main_frame, text="File List", padding=10)
        output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.list_output = scrolledtext.ScrolledText(output_frame, wrap=tk.WORD, font=('Courier New', 9))
        self.list_output.pack(fill=tk.BOTH, expand=True)
        
    def create_key_value_tab(self):
        """Create the key-value formatter tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🔧 Key-Value Format")
        
        # Main container
        main_frame = ttk.Frame(frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = ttk.Label(main_frame, text="Key-Value Pair Formatter", style='Title.TLabel')
        title.pack(pady=(0, 20))
        
        # Instructions
        instructions = ttk.Label(main_frame, text="Paste your text below and click 'Format' to add colons between key-value pairs")
        instructions.pack(pady=(0, 10))
        
        # Input/Output frame
        io_frame = ttk.Frame(main_frame)
        io_frame.pack(fill=tk.BOTH, expand=True)
        
        # Input frame (left side)
        input_frame = ttk.LabelFrame(io_frame, text="Input Text", padding=10)
        input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.kv_input = scrolledtext.ScrolledText(input_frame, wrap=tk.WORD, height=20)
        self.kv_input.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Sample text
        sample_text = """Fracción del tornillo
1/2 in (0.5')
Tamaño del orificio
0.56 in (14 mm)
Longitud Total
82 mm"""
        self.kv_input.insert(tk.END, sample_text)
        
        # Output frame (right side)
        output_frame = ttk.LabelFrame(io_frame, text="Formatted Output", padding=10)
        output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.kv_output = scrolledtext.ScrolledText(output_frame, wrap=tk.WORD, height=20)
        self.kv_output.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Format Text", command=self.format_key_value).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Clear", command=self.clear_key_value).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Copy Output", command=self.copy_key_value).pack(side=tk.LEFT)
        
    def create_sku_mapping_tab(self):
        """Create the SKU mapping tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🏷️ SKU Mapping")
        
        # Main container
        main_frame = ttk.Frame(frame)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = ttk.Label(main_frame, text="SKU Mapping File Renamer", style='Title.TLabel')
        title.pack(pady=(0, 20))
        
        # Input frame (left side)
        input_frame = ttk.LabelFrame(main_frame, text="Configuration", padding=10)
        input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Directory path
        ttk.Label(input_frame, text="Directory Path:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        path_frame = ttk.Frame(input_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.sku_path = tk.StringVar(value=".")
        ttk.Entry(path_frame, textvariable=self.sku_path).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(path_frame, text="Browse", command=lambda: self.browse_directory(self.sku_path)).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Rename version
        ttk.Label(input_frame, text="Rename To:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.sku_version = ttk.Combobox(input_frame, values=["All Uppercase (Clean)", "Lowercase/Stripped", "Windows Safe"], state="readonly")
        self.sku_version.pack(fill=tk.X, pady=(0, 10))
        self.sku_version.set("All Uppercase (Clean)")
        
        # File extension
        ttk.Label(input_frame, text="File Extension:", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.sku_extension = tk.StringVar(value="html")
        ttk.Entry(input_frame, textvariable=self.sku_extension).pack(fill=tk.X, pady=(0, 10))
        
        # Mapping content
        ttk.Label(input_frame, text="Mapping Data (optional):", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        self.sku_mapping = scrolledtext.ScrolledText(input_frame, height=8, wrap=tk.WORD)
        self.sku_mapping.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Sample mapping data
        sample_mapping = """actisense: NGW-1-AIS -> ngw1ais -> NGW_1_AIS.html
airmar: B45-DO-0 -> b45do0 -> B45_DO_0.html
garmin: 10-02259-00 -> 100225900 -> 10_02259_00.html"""
        self.sku_mapping.insert(tk.END, sample_mapping)
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Preview Changes", command=self.preview_sku_mapping).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Execute Rename", command=self.execute_sku_mapping, style='Accent.TButton').pack(side=tk.LEFT)
        
        # Preview frame (right side)
        preview_frame = ttk.LabelFrame(main_frame, text="Preview", padding=10)
        preview_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.sku_preview = scrolledtext.ScrolledText(preview_frame, wrap=tk.WORD, font=('Courier New', 9))
        self.sku_preview.pack(fill=tk.BOTH, expand=True)
        
    def create_status_bar(self):
        """Create status bar at bottom"""
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    # Utility methods
    def browse_directory(self, var):
        """Browse for directory"""
        directory = filedialog.askdirectory()
        if directory:
            var.set(directory)
            
    def set_status(self, message):
        """Update status bar"""
        self.status_var.set(message)
        self.root.update_idletasks()
        
    def run_in_thread(self, func):
        """Run function in separate thread"""
        threading.Thread(target=func, daemon=True).start()
        
    # Tab-specific methods
    def on_list_type_change(self, event=None):
        """Show/hide custom extension field"""
        if self.list_type.get() == "Custom Extension":
            self.custom_ext_frame.pack(pady=(0, 10))
        else:
            self.custom_ext_frame.pack_forget()
            
    def preview_rename(self):
        """Preview file renaming"""
        def preview_task():
            self.set_status("Scanning files...")
            try:
                directory = Path(self.rename_directory.get())
                if not directory.exists():
                    self.rename_preview.delete(1.0, tk.END)
                    self.rename_preview.insert(tk.END, "Error: Directory not found!")
                    return
                
                operation = self.rename_operation.get()
                text_to_remove = self.rename_text.get()
                extension = self.rename_extension.get()
                
                files_to_rename = []
                
                for file_path in directory.rglob(f"*.{extension}"):
                    old_name = file_path.name
                    new_name = None
                    
                    if operation == "Remove Prefix" and old_name.startswith(text_to_remove):
                        new_name = old_name[len(text_to_remove):]
                    elif operation == "Remove Suffix":
                        suffix_pattern = f"{text_to_remove}.{extension}"
                        if old_name.endswith(suffix_pattern):
                            new_name = old_name[:-len(suffix_pattern)] + f".{extension}"
                    elif operation == "Clean Special Characters":
                        name_without_ext = file_path.stem
                        clean_name = re.sub(r"[^a-zA-Z0-9]", "", name_without_ext)
                        new_name = f"{clean_name}.{extension}"
                    
                    if new_name and new_name != old_name:
                        files_to_rename.append((str(file_path), old_name, new_name))
                
                # Display results
                self.rename_preview.delete(1.0, tk.END)
                if not files_to_rename:
                    self.rename_preview.insert(tk.END, "No files found matching the criteria.")
                else:
                    self.rename_preview.insert(tk.END, f"Found {len(files_to_rename)} files to rename:\n\n")
                    for file_path, old_name, new_name in files_to_rename:
                        self.rename_preview.insert(tk.END, f"{old_name} → {new_name}\n")
                        
                self.set_status(f"Preview complete - {len(files_to_rename)} files found")
                
            except Exception as e:
                self.rename_preview.delete(1.0, tk.END)
                self.rename_preview.insert(tk.END, f"Error: {str(e)}")
                self.set_status("Preview failed")
                
        self.run_in_thread(preview_task)
        
    def execute_rename(self):
        """Execute file renaming"""
        if not messagebox.askyesno("Confirm", "Are you sure you want to rename these files? This cannot be undone!"):
            return
            
        def rename_task():
            self.set_status("Renaming files...")
            try:
                directory = Path(self.rename_directory.get())
                operation = self.rename_operation.get()
                text_to_remove = self.rename_text.get()
                extension = self.rename_extension.get()
                
                renamed_count = 0
                errors = []
                
                for file_path in directory.rglob(f"*.{extension}"):
                    old_name = file_path.name
                    new_name = None
                    
                    if operation == "Remove Prefix" and old_name.startswith(text_to_remove):
                        new_name = old_name[len(text_to_remove):]
                    elif operation == "Remove Suffix":
                        suffix_pattern = f"{text_to_remove}.{extension}"
                        if old_name.endswith(suffix_pattern):
                            new_name = old_name[:-len(suffix_pattern)] + f".{extension}"
                    elif operation == "Clean Special Characters":
                        name_without_ext = file_path.stem
                        clean_name = re.sub(r"[^a-zA-Z0-9]", "", name_without_ext)
                        new_name = f"{clean_name}.{extension}"
                    
                    if new_name and new_name != old_name:
                        new_path = file_path.parent / new_name
                        if not new_path.exists():
                            try:
                                file_path.rename(new_path)
                                renamed_count += 1
                            except Exception as e:
                                errors.append(f"{old_name}: {str(e)}")
                        else:
                            errors.append(f"{old_name}: Target already exists")
                
                # Show results
                result_message = f"Successfully renamed {renamed_count} files"
                if errors:
                    result_message += f"\n\nErrors ({len(errors)}):\n" + "\n".join(errors[:10])
                    if len(errors) > 10:
                        result_message += f"\n... and {len(errors) - 10} more errors"
                
                messagebox.showinfo("Rename Complete", result_message)
                self.set_status(f"Rename complete - {renamed_count} files renamed")
                
                # Refresh preview
                self.preview_rename()
                
            except Exception as e:
                messagebox.showerror("Error", f"Rename failed: {str(e)}")
                self.set_status("Rename failed")
                
        self.run_in_thread(rename_task)
        
    def generate_tree(self):
        """Generate directory tree"""
        def tree_task():
            self.set_status("Generating directory tree...")
            try:
                path = Path(self.tree_path.get())
                if not path.exists():
                    self.tree_output.delete(1.0, tk.END)
                    self.tree_output.insert(tk.END, "Error: Path not found!")
                    return
                
                max_depth = self.tree_depth.get()
                max_depth = int(max_depth) if max_depth.strip() else None
                
                show_files = self.tree_show_files.get()
                exclude_dirs = [d.strip() for d in self.tree_exclude_dirs.get().split(',') if d.strip()]
                exclude_exts = [e.strip() for e in self.tree_exclude_exts.get().split(',') if e.strip()]
                
                def build_tree(current_path, prefix="", depth=0):
                    if max_depth and depth >= max_depth:
                        return []
                    
                    items = []
                    try:
                        entries = sorted(current_path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
                        
                        for i, entry in enumerate(entries):
                            if entry.name in exclude_dirs:
                                continue
                                
                            if entry.is_file():
                                if not show_files:
                                    continue
                                if entry.suffix.lower() in exclude_exts:
                                    continue
                            
                            is_last = i == len([e for e in entries if e.name not in exclude_dirs])
                            current_prefix = "└── " if is_last else "├── "
                            next_prefix = "    " if is_last else "│   "
                            
                            if entry.is_dir():
                                items.append(f"{prefix}{current_prefix}{entry.name}/")
                                items.extend(build_tree(entry, prefix + next_prefix, depth + 1))
                            else:
                                try:
                                    size = entry.stat().st_size
                                    if size < 1024:
                                        size_str = f"{size} B"
                                    elif size < 1024 * 1024:
                                        size_str = f"{size/1024:.1f} KB"
                                    else:
                                        size_str = f"{size/(1024*1024):.1f} MB"
                                    items.append(f"{prefix}{current_prefix}{entry.name} ({size_str})")
                                except:
                                    items.append(f"{prefix}{current_prefix}{entry.name}")
                                    
                    except PermissionError:
                        items.append(f"{prefix}└── [Permission Denied]")
                        
                    return items
                
                tree_lines = [f"Directory Tree for: {path}"]
                tree_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                tree_lines.append("")
                tree_lines.append(f"{path.name}/")
                tree_lines.extend(build_tree(path))
                
                self.tree_output.delete(1.0, tk.END)
                self.tree_output.insert(tk.END, "\n".join(tree_lines))
                
                self.set_status("Directory tree generated")
                
            except Exception as e:
                self.tree_output.delete(1.0, tk.END)
                self.tree_output.insert(tk.END, f"Error: {str(e)}")
                self.set_status("Tree generation failed")
                
        self.run_in_thread(tree_task)
        
    def save_tree(self):
        """Save directory tree to file"""
        content = self.tree_output.get(1.0, tk.END).strip()
        if not content or "Error:" in content:
            messagebox.showwarning("No Content", "Please generate a directory tree first")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Directory Tree"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Success", f"Directory tree saved to {filename}")
                self.set_status(f"Tree saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
        
    def list_files(self):
        """List files by type"""
        def list_task():
            self.set_status("Listing files...")
            try:
                path = Path(self.list_path.get())
                if not path.exists():
                    self.list_output.delete(1.0, tk.END)
                    self.list_output.insert(tk.END, "Error: Path not found!")
                    return
                
                file_type = self.list_type.get()
                files = []
                
                if file_type == "Folders Only":
                    files = [item.name for item in path.iterdir() if item.is_dir()]
                elif file_type == "HTML Files":
                    files = [item.name for item in path.iterdir() if item.is_file() and item.suffix.lower() in ['.html', '.htm']]
                elif file_type == "All Files":
                    files = [item.name for item in path.iterdir() if item.is_file()]
                elif file_type == "Custom Extension":
                    ext = self.list_custom_ext.get().lower()
                    if not ext.startswith('.'):
                        ext = f'.{ext}'
                    files = [item.name for item in path.iterdir() if item.is_file() and item.suffix.lower() == ext]
                
                files.sort()
                
                # Display results
                result = f"File List for: {path}\n"
                result += f"Type: {file_type}\n"
                result += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                
                for file in files:
                    result += f"{file}\n"
                    
                result += f"\nTotal: {len(files)} items found"
                
                self.list_output.delete(1.0, tk.END)
                self.list_output.insert(tk.END, result)
                
                self.set_status(f"Listed {len(files)} files")
                
            except Exception as e:
                self.list_output.delete(1.0, tk.END)
                self.list_output.insert(tk.END, f"Error: {str(e)}")
                self.set_status("File listing failed")
                
        self.run_in_thread(list_task)
        
    def save_file_list(self):
        """Save file list to file"""
        content = self.list_output.get(1.0, tk.END).strip()
        if not content or "Error:" in content:
            messagebox.showwarning("No Content", "Please generate a file list first")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save File List"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Success", f"File list saved to {filename}")
                self.set_status(f"List saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
                
    def format_key_value(self):
        """Format key-value pairs"""
        input_text = self.kv_input.get(1.0, tk.END).strip()
        if not input_text:
            messagebox.showwarning("No Input", "Please enter some text to format")
            return
            
        lines = [line.strip() for line in input_text.split('\n') if line.strip()]
        formatted = []
        
        for i in range(0, len(lines), 2):
            key = lines[i]
            value = lines[i + 1] if i + 1 < len(lines) else ""
            
            if key and value:
                formatted.append(f"{key}: {value}")
            elif key:
                formatted.append(key)
        
        self.kv_output.delete(1.0, tk.END)
        self.kv_output.insert(tk.END, '\n'.join(formatted))
        self.set_status("Text formatted")
        
    def clear_key_value(self):
        """Clear key-value input and output"""
        self.kv_input.delete(1.0, tk.END)
        self.kv_output.delete(1.0, tk.END)
        self.set_status("Cleared")
        
    def copy_key_value(self):
        """Copy formatted output to clipboard"""
        content = self.kv_output.get(1.0, tk.END).strip()
        if not content:
            messagebox.showwarning("No Content", "Please format some text first")
            return
            
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        messagebox.showinfo("Success", "Formatted text copied to clipboard!")
        self.set_status("Copied to clipboard")
        
    def preview_sku_mapping(self):
        """Preview SKU mapping changes"""
        def preview_task():
            self.set_status("Previewing SKU mapping...")
            try:
                directory = Path(self.sku_path.get())
                if not directory.exists():
                    self.sku_preview.delete(1.0, tk.END)
                    self.sku_preview.insert(tk.END, "Error: Directory not found!")
                    return
                
                version = self.sku_version.get()
                extension = self.sku_extension.get()
                mapping_content = self.sku_mapping.get(1.0, tk.END).strip()
                
                # Parse mapping data if provided
                sku_map = {}
                if mapping_content:
                    for line in mapping_content.split('\n'):
                        line = line.strip()
                        if not line or line.startswith('#'):
                            continue
                        try:
                            # Parse format: brand: original -> lower -> windows
                            if ':' in line and '->' in line:
                                parts = line.split(':', 1)[1].strip().split('->')
                                if len(parts) >= 3:
                                    original = parts[0].strip()
                                    lower = parts[1].strip()
                                    windows = parts[2].strip().replace('.html', '')
                                    sku_map[original] = {
                                        'lower': lower,
                                        'windows': windows,
                                        'upperclean': re.sub(r'[^A-Z0-9]', '', original.upper())
                                    }
                        except:
                            continue
                
                files_to_rename = []
                
                for file_path in directory.rglob(f"*.{extension}"):
                    old_name = file_path.name
                    new_name = None
                    
                    if version == "All Uppercase (Clean)":
                        # Clean special characters and make uppercase
                        name_without_ext = file_path.stem
                        new_name = f"{re.sub(r'[^A-Z0-9]', '', name_without_ext.upper())}.{extension}"
                    elif mapping_content and sku_map:
                        # Use mapping data
                        name_without_ext = file_path.stem
                        for original, mappings in sku_map.items():
                            if name_without_ext == original or name_without_ext in mappings.values():
                                if version == "Lowercase/Stripped":
                                    new_name = f"{mappings['lower']}.{extension}"
                                elif version == "Windows Safe":
                                    new_name = f"{mappings['windows']}.{extension}"
                                break
                    
                    if new_name and new_name != old_name:
                        files_to_rename.append((old_name, new_name))
                
                # Display results
                self.sku_preview.delete(1.0, tk.END)
                if not files_to_rename:
                    self.sku_preview.insert(tk.END, "No files found for SKU mapping.")
                else:
                    self.sku_preview.insert(tk.END, f"Found {len(files_to_rename)} files for SKU mapping:\n\n")
                    for old_name, new_name in files_to_rename:
                        self.sku_preview.insert(tk.END, f"{old_name} → {new_name}\n")
                        
                self.set_status(f"SKU preview complete - {len(files_to_rename)} files found")
                
            except Exception as e:
                self.sku_preview.delete(1.0, tk.END)
                self.sku_preview.insert(tk.END, f"Error: {str(e)}")
                self.set_status("SKU preview failed")
                
        self.run_in_thread(preview_task)
        
    def execute_sku_mapping(self):
        """Execute SKU mapping rename"""
        if not messagebox.askyesno("Confirm", "Are you sure you want to rename these files using SKU mapping? This cannot be undone!"):
            return
            
        def sku_task():
            self.set_status("Executing SKU mapping...")
            try:
                directory = Path(self.sku_path.get())
                version = self.sku_version.get()
                extension = self.sku_extension.get()
                mapping_content = self.sku_mapping.get(1.0, tk.END).strip()
                
                # Parse mapping data if provided
                sku_map = {}
                if mapping_content:
                    for line in mapping_content.split('\n'):
                        line = line.strip()
                        if not line or line.startswith('#'):
                            continue
                        try:
                            if ':' in line and '->' in line:
                                parts = line.split(':', 1)[1].strip().split('->')
                                if len(parts) >= 3:
                                    original = parts[0].strip()
                                    lower = parts[1].strip()
                                    windows = parts[2].strip().replace('.html', '')
                                    sku_map[original] = {
                                        'lower': lower,
                                        'windows': windows,
                                        'upperclean': re.sub(r'[^A-Z0-9]', '', original.upper())
                                    }
                        except:
                            continue
                
                renamed_count = 0
                errors = []
                
                for file_path in directory.rglob(f"*.{extension}"):
                    old_name = file_path.name
                    new_name = None
                    
                    if version == "All Uppercase (Clean)":
                        name_without_ext = file_path.stem
                        new_name = f"{re.sub(r'[^A-Z0-9]', '', name_without_ext.upper())}.{extension}"
                    elif mapping_content and sku_map:
                        name_without_ext = file_path.stem
                        for original, mappings in sku_map.items():
                            if name_without_ext == original or name_without_ext in mappings.values():
                                if version == "Lowercase/Stripped":
                                    new_name = f"{mappings['lower']}.{extension}"
                                elif version == "Windows Safe":
                                    new_name = f"{mappings['windows']}.{extension}"
                                break
                    
                    if new_name and new_name != old_name:
                        new_path = file_path.parent / new_name
                        if not new_path.exists():
                            try:
                                file_path.rename(new_path)
                                renamed_count += 1
                            except Exception as e:
                                errors.append(f"{old_name}: {str(e)}")
                        else:
                            errors.append(f"{old_name}: Target already exists")
                
                # Show results
                result_message = f"Successfully renamed {renamed_count} files using SKU mapping"
                if errors:
                    result_message += f"\n\nErrors ({len(errors)}):\n" + "\n".join(errors[:10])
                    if len(errors) > 10:
                        result_message += f"\n... and {len(errors) - 10} more errors"
                
                messagebox.showinfo("SKU Mapping Complete", result_message)
                self.set_status(f"SKU mapping complete - {renamed_count} files renamed")
                
                # Refresh preview
                self.preview_sku_mapping()
                
            except Exception as e:
                messagebox.showerror("Error", f"SKU mapping failed: {str(e)}")
                self.set_status("SKU mapping failed")
                
        self.run_in_thread(sku_task)
        
    def run(self):
        """Start the GUI application"""
        self.set_status("File Manager Toolkit Ready")
        self.root.mainloop()

def main():
    """Main entry point"""
    try:
        app = FileManagerGUI()
        app.run()
    except Exception as e:
        # Show error in a simple dialog if GUI fails to start
        import tkinter.messagebox as mb
        mb.showerror("Startup Error", f"Failed to start File Manager Toolkit:\n\n{str(e)}")

if __name__ == "__main__":
    main()