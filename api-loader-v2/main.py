from daily_loader import DailyLoader
from async_loader import AsyncLoader

if __name__ == '__main__':
    d = DailyLoader()
    d.load()

    a_loader = AsyncLoader()
    a_loader.load_all(a_loader.series, d.series)