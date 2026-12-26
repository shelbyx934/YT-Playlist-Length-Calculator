import yt_dlp
import os

os.system("")

# Colors
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
MAGENTA = "\033[35m"
BLUE = "\033[34m"
RED = "\033[31m"

class YouTube:

    def __init__(self,url):
        self.url = url

    def get_playlist_data(self):
        ydl_config = {
            "quiet" : True,
            "ignoreerros" : True,
            "skip_download" :True,
            "extract_flat" : True
        }

        with yt_dlp.YoutubeDL(ydl_config) as ydl:
            info = ydl.extract_info(self.url,download=False)

        # entries = []
        # for e in info.get("entries",[]):
        #     if e and e.get("duration") is not None:
        #         entries.append(e)
        if not info:
            print(f"{RED}Playlist not found or is private.{RESET}\n")
            return

        # Using Python List Comprehension
        entries = [e for e in info.get("entries",[]) if e and e.get("duration") is not None]
        if "entries" not in info:
            print(f"{RED}That looks like a single video, not a playlist.{RESET}\n")
            return

        
        lengths = [int(e["duration"]) for e in entries]



        # Convert Total Length(in seconds) into HH:MM::SS format
        hours, remainder = divmod(sum(lengths),3600)
        minutes, seconds = divmod(remainder,60)

        title = info.get("title") or "Unknown Playlist"
        channel = info.get("channel") or info.get("uploader") or "Unknown Channel"
        video_count = len(entries)

        border = f"{BLUE}{BOLD}{'=' * 55}{RESET}"
        print(f"\n{border}")
        print(f"{BOLD}{CYAN}  Title        :{RESET} {title}")
        print(f"{BOLD}{MAGENTA}  Channel Name :{RESET} {channel}")
        print(f"{BOLD}{YELLOW}  No. of Videos:{RESET} {video_count}")
        print(f"{BOLD}{GREEN}  Total Length :{RESET} {BOLD}{hours:02}:{minutes:02}:{seconds:02}{RESET}")
        print(f"{border}\n")

if __name__ == '__main__':
    print(f"{BOLD}{CYAN}=== YouTube Playlist Length Calculator ==={RESET}")
    print(f"{YELLOW}Type 'q' to quit.{RESET}\n")

    while True:
        # url = "https://youtube.com/playlist?list=PLEYgx5hMdopw&si=vVXGsbkiHvSe9n8t"
        url = input(f"{BOLD}{YELLOW}Enter Playlist URL : {RESET}").strip()

        if not url:
            print(f"{RED}Please enter a valid URL.{RESET}\n")
            continue
        
        if "list=" not in url:
            print(f"{RED}Please enter a valid YouTube playlist URL (must contain 'list=').{RESET}\n")
            continue

        if url.lower() == "q":
            print(f"{CYAN}Goodbye!{RESET}")
            break


        try:
            yt_playlist = YouTube(url)
            yt_playlist.get_playlist_data()
        except Exception as e:
            print(f"{RED}Error: {e}{RESET}\n")