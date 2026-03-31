import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import shutil

class PrefixRemoverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("File Prefix Remover")
        self.root.geometry("600x500")
        
        # Variables
        self.folder_path = tk.StringVar()
        self.prefix_text = tk.StringVar()
        self.files_to_rename = []
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Folder selection
        ttk.Label(main_frame, text="Select Folder:").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        folder_frame = ttk.Frame(main_frame)
        folder_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Entry(folder_frame, textvariable=self.folder_path, width=50).grid(row=0, column=0, sticky=(tk.W, tk.E))
        ttk.Button(folder_frame, text="Browse", command=self.browse_folder).grid(row=0, column=1, padx=(5, 0))
        
        folder_frame.columnconfigure(0, weight=1)
        
        # Prefix input
        ttk.Label(main_frame, text="Prefix to Remove:").grid(row=2, column=0, sticky=tk.W, pady=(20, 5))
        prefix_entry = ttk.Entry(main_frame, textvariable=self.prefix_text, width=30)
        prefix_entry.grid(row=3, column=0, sticky=tk.W, pady=5)
        prefix_entry.bind('<KeyRelease>', self.update_preview)
        
        # Preview section
        ttk.Label(main_frame, text="Preview (files that will be renamed):").grid(row=4, column=0, sticky=tk.W, pady=(20, 5))
        
        # Create frame for listbox and scrollbar
        preview_frame = ttk.Frame(main_frame)
        preview_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Listbox with scrollbar
        self.preview_listbox = tk.Listbox(preview_frame, height=15, width=70)
        scrollbar = ttk.Scrollbar(preview_frame, orient=tk.VERTICAL, command=self.preview_listbox.yview)
        self.preview_listbox.config(yscrollcommand=scrollbar.set)
        
        self.preview_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Refresh Preview", command=self.update_preview).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(button_frame, text="Remove Prefixes", command=self.remove_prefixes).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(button_frame, text="Exit", command=self.root.quit).grid(row=0, column=2)
        
        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(5, weight=1)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)
            self.update_preview()
    
    def update_preview(self, event=None):
        self.preview_listbox.delete(0, tk.END)
        self.files_to_rename = []
        
        if not self.folder_path.get() or not self.prefix_text.get():
            return
            
        try:
            folder = self.folder_path.get()
            prefix = self.prefix_text.get()
            
            if not os.path.exists(folder):
                self.preview_listbox.insert(tk.END, "Error: Folder does not exist")
                return
                
            files = os.listdir(folder)
            matching_files = [f for f in files if f.startswith(prefix) and os.path.isfile(os.path.join(folder, f))]
            
            if not matching_files:
                self.preview_listbox.insert(tk.END, f"No files found with prefix '{prefix}'")
                return
                
            for filename in matching_files:
                new_name = filename[len(prefix):]
                if new_name:  # Make sure we don't create empty filenames
                    self.files_to_rename.append((filename, new_name))
                    self.preview_listbox.insert(tk.END, f"{filename} → {new_name}")
                    
            if not self.files_to_rename:
                self.preview_listbox.insert(tk.END, "No valid renames (would result in empty filenames)")
                
        except Exception as e:
            self.preview_listbox.insert(tk.END, f"Error: {str(e)}")
    
    def remove_prefixes(self):
        if not self.files_to_rename:
            messagebox.showwarning("No Files", "No files to rename. Please check your folder and prefix.")
            return
            
        # Confirm action
        result = messagebox.askyesno(
            "Confirm Rename", 
            f"Are you sure you want to rename {len(self.files_to_rename)} files?\n\n"
            "This action cannot be undone!"
        )
        
        if not result:
            return
            
        folder = self.folder_path.get()
        success_count = 0
        errors = []
        
        for old_name, new_name in self.files_to_rename:
            try:
                old_path = os.path.join(folder, old_name)
                new_path = os.path.join(folder, new_name)
                
                # Check if new filename already exists
                if os.path.exists(new_path):
                    errors.append(f"Cannot rename '{old_name}': '{new_name}' already exists")
                    continue
                    
                os.rename(old_path, new_path)
                success_count += 1
                
            except Exception as e:
                errors.append(f"Error renaming '{old_name}': {str(e)}")
        
        # Show results
        message = f"Successfully renamed {success_count} files."
        if errors:
            message += f"\n\nErrors encountered:\n" + "\n".join(errors[:5])
            if len(errors) > 5:
                message += f"\n... and {len(errors) - 5} more errors"
                
        if errors:
            messagebox.showwarning("Rename Complete with Errors", message)
        else:
            messagebox.showinfo("Rename Complete", message)
            
        # Refresh preview
        self.update_preview()

def main():
    root = tk.Tk()
    app = PrefixRemoverGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()