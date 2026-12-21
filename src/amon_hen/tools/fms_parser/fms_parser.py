import copy
from dataclasses import dataclass, asdict
from datetime import date, datetime
import logging

from bs4 import BeautifulSoup

from . import config
from amon_hen.common.http import http_get
from amon_hen.common.log_config import setup_logging

# Logging setup
logger = logging.getLogger(__name__)


@dataclass
class Notice:
    title: str
    location: str
    date: datetime
    release_type: str
    bureau: str
    tags: list
    transmittal: str
    link: str

    @property
    def as_dict(self) -> dict:
        return asdict(self)
        
def _get_fms_links(search_date):
    """
    Initiate an FMS search using a given search date to retreive notice links.
    """
    search_date_month = search_date.strftime("%m")
    search_date_year = search_date.strftime("%Y")

    logger.debug(
        "Fetching FMS notice links using search month %s and search year %s...",
        search_date_month,
        search_date_year,
    )
    
    params = copy.deepcopy(config.FMS_PARAMS)

    # Search by date
    params["coll_filter_month"] = search_date_month
    params["coll_filter_year"] = search_date_year
    
    response = http_get(
        url=config.FMS_SEARCH_URL, params=params, headers=config.FMS_HEADERS
    )
    
    soup = BeautifulSoup(markup=response.content, features="html.parser")
    
    search_results = soup.find(class_="collection-results")
    fms_links = [fms_link["href"] for fms_link in search_results.find_all("a")]    
    
    return fms_links
    
def _process_fms_notice(fms_link):
    """
    Parse information from each notice found on the FMS table.
    """
    response = http_get(
        url=fms_link
    )

    soup = BeautifulSoup(markup=response.content, features="html.parser")

    date_string = soup.find(class_="article-meta__publish-date").get_text(strip=True)
    tags_list = soup.find(class_="related-tags__pills")
    transmittal_paragraphs = [p.get_text() for p in soup.find(class_="entry-content").find_all("div", recursive=False)[:-2]]

    result = Notice(
        title=soup.find("h1").get_text(strip=True),
        location=soup.find("h1").get_text(strip=True).split("–")[0].strip(),
        date=datetime.strptime(date_string, "%B %d, %Y"),
        release_type=soup.find(class_="doctype-meta").get_text(strip=True),
        bureau=soup.find(class_="article-meta__author-bureau").get_text(strip=True),
        tags = [tag.get_text(strip=True) for tag in tags_list.find_all("a")],
        transmittal="".join(transmittal_paragraphs).strip(),
        link=fms_link
    )

    return result
    
def _fms_parser(search_date):
    """
    Get the FMS notifications pages and return relevant information on them.
    """
    results = []
    
    fms_links = _get_fms_links(search_date=search_date)
    
    for fms_link in fms_links:        
        results.append(_process_fms_notice(fms_link))
    
    return results
    
def _validate_arguments(search_date):
    """
    Ensure that inputted arguments are of valid types, values, etc.
    """
    # search_date must either be datetime.date object or ISO string
    if isinstance(search_date, str):
        search_date = date.fromisoformat(search_date)
    elif not isinstance(search_date, date):
        raise TypeError("search_date must be a datetime.date object or an ISO string.")

    return search_date

def _log_results(results):
    """
    Log the results of the parsing process.
    """
    if not results:
        logger.info("no sales notifications found")

        return

    for result in results:
        logger.info(
            "%s sales notification %s | title: %s",
            result.date.strftime("%Y-%m-%d"),
            result.release_type,
            result.title,
        )


def run(search_date):
    """
    Execute the fms_parser workflow.
    """
    # Setup logging
    setup_logging()

    logger.debug("Starting fms_parser...")
    logger.debug("Argument search_date: %s", search_date)

    search_date  = _validate_arguments(search_date=search_date)

    results = _fms_parser(search_date=search_date)

    _log_results(results)

    logger.debug("Stopping fms_parser")

    return results
