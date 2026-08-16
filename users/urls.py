from core.router import router
from users.views import user_list_view, user_add_view, user_delete_view

router.add_route("/users/", user_list_view)
router.add_route("/users/delete/<int:id>/", user_delete_view)
router.add_route("/users/add/", user_add_view)