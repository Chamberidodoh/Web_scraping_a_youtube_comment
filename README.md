# Web Scrapping Comment 
- This script will take URLs of YouTube videos and generate CSV files with usernames and comments.
- Supports scraping multiple videos in one session with custom filenames for each CSV file.

### Features
- **Interactive URL Input** - Enter YouTube video URLs when prompted
- **Multiple CSV Files** - Scrape comments from multiple videos and save to separate CSV files
- **Custom Filenames** - Specify custom names for each CSV file
- **File Overwrite Protection** - Script prompts before overwriting existing files
- **Error Handling** - Gracefully handles errors for individual URLs without stopping the process
- **Progress Feedback** - Shows comment count and success messages

### Prerequisites
- You need to have selenium installed for web automation.
- Run the below command to install selenium:
```bash
pip install selenium
```

### How to run the script
1. Run the script:
```bash
python webscrapindcomment.py
```
2. When prompted, enter a YouTube video URL (e.g., `https://www.youtube.com/watch?v=VIDEO_ID`)
3. Specify a filename for the CSV file (without the .csv extension)
4. The script will scrape comments and save them to the CSV file
5. Enter another URL to scrape more videos, or type `quit` to exit

### Example Usage
```
Enter YouTube video URL (or 'quit' to exit): https://www.youtube.com/watch?v=kuRkHywnepw
Enter CSV filename (without extension, e.g., 'comments'): video1_comments
Successfully saved 150 comments to 'video1_comments.csv'

Enter YouTube video URL (or 'quit' to exit): https://www.youtube.com/watch?v=ANOTHER_VIDEO_ID
Enter CSV filename (without extension, e.g., 'comments'): video2_comments
Successfully saved 200 comments to 'video2_comments.csv'

Enter YouTube video URL (or 'quit' to exit): quit
Exiting...
```


## *Author Name*
[chamberidodoh](https://github.com/chamberidodoh)
