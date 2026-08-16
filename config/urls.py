from core.router import router
from core.monitor import monitor_dashboard_view
from core.response import Response

import users.urls
import products.urls

def home_view(request):
    with open("templates/home.html", "r", encoding="utf-8") as f:
        return Response(content=f.read())

router.add_route("/", home_view)
router.add_route("/monitor/", monitor_dashboard_view)