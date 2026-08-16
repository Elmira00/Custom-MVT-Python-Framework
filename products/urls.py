
from core.router import router
from products.views import product_list_view, product_add_view, product_delete_view

router.add_route("/products/", product_list_view)
router.add_route("/products/add/", product_add_view)
router.add_route("/products/delete/<int:id>/", product_delete_view) 