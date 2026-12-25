from datetime import date, datetime

from flask import render_template, request

from amon_hen.tools import fms_parser


def handle(script):
    results = None
    search_date = datetime.now().strftime("%Y-%m")

    if request.method == "POST":
        search_date = request.form["search_date"]

        results = fms_parser.run(
            search_date=datetime.strptime(request.form["search_date"], "%Y-%m")
        )

    return render_template(
        "fms_parser.html",
        title=script["name"],
        description=script["description"],
        back_link_visibility="visible",
        search_date=search_date,
        results=results,
    )
