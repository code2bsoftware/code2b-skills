"""Display labels."""


def order_label(order_id, total_text):
    return " ".join(["Order", str(order_id), total_text])


def customer_label(name):
    return name.strip().title()


def sku_label(sku):
    return sku.upper()
