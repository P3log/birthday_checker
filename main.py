import sys
import curses
from curses import wrapper
from bdchecker import BDChecker


class GUI:

    def __init__(self, bdchecker: BDChecker):
        self.bdchecker = bdchecker
        wrapper(self.on_screen)


    def get_title(self):
        title = r"""
  ___ _     _   _       _                _           _           
 | _ |_)_ _| |_| |_  __| |__ _ _  _   __| |_  ___ __| |_____ _ _ 
 | _ \ | '_|  _| ' \/ _` / _` | || | / _| ' \/ -_) _| / / -_) '_|
 |___/_|_|  \__|_||_\__,_\__,_|\_, | \__|_||_\___\__|_\_\___|_|  
                                |__/                     By P3log  
            """
        return title


    def get_today(self):
        date = self.bdchecker.get_today()
        return date.strftime("%d/%m/%Y")


    def init_colors(self):
        try:
            curses.use_default_colors()
            default_bg = -1
            curses.init_pair(2, curses.COLOR_CYAN, default_bg)
        except Exception:
            default_bg = curses.COLOR_BLACK
            curses.init_pair(2, curses.COLOR_CYAN, default_bg)

        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_RED)
        curses.init_pair(5, curses.COLOR_WHITE, curses.COLOR_GREEN)
        curses.init_pair(6, curses.COLOR_RED, default_bg)
        curses.init_pair(7, curses.COLOR_GREEN, default_bg)
        curses.init_pair(8, curses.COLOR_MAGENTA, default_bg)

        self.COLOR_DEFAULT = curses.color_pair(0)
        self.COLOR_CYAN = curses.color_pair(2)
        self.COLOR_YELLOW = curses.color_pair(3)
        self.COLOR_STRONG_RED = curses.color_pair(4)
        self.COLOR_STRONG_GREEN = curses.color_pair(5)
        self.COLOR_RED = curses.color_pair(6)
        self.COLOR_GREEN = curses.color_pair(7)
        self.COLOR_MAGENTA = curses.color_pair(8)


    def on_screen(self, stdscr):
        self.init_colors()
        stdscr.clear()
        stdscr.addstr(0, 0, self.get_title(), self.COLOR_CYAN)   # title
        stdscr.addstr(7, 50, self.get_today(), self.COLOR_YELLOW) # date

        # Birthdays
        line_number = 7
        if not self.bdchecker.check_if_events_today():
            stdscr.addstr(7, 1, "No birthday today", self.COLOR_RED)
        else:
            stdscr.addstr(7, 1, "Birthdays today :", self.COLOR_MAGENTA)
            bd_list = self.bdchecker.get_birthdays();
            line_number = 8
            for b in bd_list:
                stdscr.addstr(line_number, 4, b.display(), self.COLOR_GREEN)
                line_number += 1
        
        stdscr.addstr(line_number+2, 0, "Press a key to continue ")
        stdscr.refresh()
        stdscr.getch()


    def get_template_colors(self, status: bool):
        if status:
            color = self.COLOR_DEFAULT
        else:
            color = self.COLOR_STRONG_RED
        return color


def main(database):
    # path = "calendar.csv"
    path = database
    bdchecker = BDChecker(path)
    g = GUI(bdchecker)

def is_csv_file(argument: str) -> bool:
    return str.lower(sys.argv[1]).split('.')[-1].strip() == 'csv'

def usage(arg0):
    print(f"Usage :     python3 ./{arg0} <DATABASE>\n\t<DATABASE>\tcsv file format. e.g.: ./main.py calendar.csv")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        usage(sys.argv[0])
        exit(0)
    if not is_csv_file(sys.argv[1]):
        raise Exception("The database provided is not a CSV file")
    main(sys.argv[1])
