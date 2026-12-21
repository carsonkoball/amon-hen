from datetime import date, datetime

from flask import render_template, request

from amon_hen.tools import fms_parser


def handle(script):
    results = None
    search_date = date.today()

    if request.method == "POST":
        search_date = datetime.strptime(request.form["search_date"], "%Y-%m")

        results = fms_parser.run(search_date=search_date)

    return render_template(
        "fms_parser.html",
        title=script["name"],
        description=script["description"],
        back_link_visibility="visible",
        search_date=search_date,
        results=results,
    )
