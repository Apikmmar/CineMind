#!/usr/bin/env python3
import os
import shutil
import glob

def clear_cache():
    """Clear all Python cache files and logs"""
    
    # Remove __pycache__ directories
    for root, dirs, files in os.walk('.'):
        for dir_name in dirs:
            if dir_name == '__pycache__':
                cache_path = os.path.join(root, dir_name)
                shutil.rmtree(cache_path)
                print(f"Removed: {cache_path}")
    
    # Remove .pyc, .pyo, .pyd files
    for pattern in ['**/*.pyc', '**/*.pyo', '**/*.pyd']:
        for file_path in glob.glob(pattern, recursive=True):
            os.remove(file_path)
            print(f"Removed: {file_path}")
    
    # Remove log files
    for log_file in glob.glob('**/*.log', recursive=True):
        os.remove(log_file)
        print(f"Removed: {log_file}")
    
    # Remove other cache directories
    cache_dirs = ['.pytest_cache', '.mypy_cache', '.coverage', '.tox', '.cache']
    for cache_dir in cache_dirs:
        if os.path.exists(cache_dir):
            shutil.rmtree(cache_dir)
            print(f"Removed: {cache_dir}")
    
    print("Cache and logs cleared successfully!")

if __name__ == "__main__":
    clear_cache()