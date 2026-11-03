from django.test import SimpleTestCase

from apps.orders.admin.order import (
    OrderAdmin,
    OrderBundleInline,
    order_amount_rows,
    toman,
)


class OrderAdminBreakdownTests(SimpleTestCase):
    def test_packs_are_shown_on_the_order_page(self):
        self.assertIn(OrderBundleInline, OrderAdmin.inlines)

    def test_amount_rows_keep_the_stored_total(self):
        rows = dict(
            order_amount_rows(
                item_sum=4_000_000,
                bundle_sum=3_000_000,
                products_price=7_000_000,
                shipping_price=100_000,
                discount_amount=0,
                total_price=7_100_000,
            )
        )
        self.assertEqual(rows["کالاهای تکی"], 4_000_000)
        self.assertEqual(rows["پک‌ها"], 3_000_000)
        self.assertEqual(rows["جمع محصولات"], 7_000_000)
        self.assertEqual(rows["مبلغ سفارش"], 7_100_000)
        self.assertEqual(toman(7_100_000), "7،100،000")
