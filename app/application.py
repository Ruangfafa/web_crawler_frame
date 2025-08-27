from app.common.config_loader import USER_LIST
from app.service.chrome_service import init_chrome
from app.service.logging_service import get_logger
from app.service.myscript_bot import myscript

logger = get_logger()

def main():
    total = len(USER_LIST)
    for i, user in enumerate(USER_LIST, start=1):
        driver = init_chrome(user)
        try:
            myscript(driver)
            logger.info(f"success {user}({i}/{total})")
        except Exception as e:
            logger.error(f"failed {user}: {e}", exc_info=True)
        finally:
            driver.quit()
    logger.info("completed")

if __name__ == "__main__":
    main()
