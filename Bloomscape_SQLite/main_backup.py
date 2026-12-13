print("MAIN.PY RUNNING:", __file__)
import sys

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog,
    QTabWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QPushButton, QMessageBox,
    QTableWidget, QTableWidgetItem, QSpinBox,
    QCheckBox, QComboBox, QTextEdit, QHeaderView,
    QAbstractItemView, QFrame
)

from PyQt5.QtCore import Qt

from database import test_connection
from customer import register_customer, login_customer
from inventory import get_all_flowers, get_flower_by_code
from flower_shop import (
    add_to_cart,
    calculate_total,
    generate_receipt
)
from orders import (
    create_order,
    get_customer_orders,
    cancel_order
)


# ==========================================
# BLOOMSCAPE PASTEL COLOR PALETTE
# ==========================================

PINK = "#E8B8C8"
DARK = "#62505A"
MUTED = "#A18D98"
PALE = "#FFF9F7"
BORDER = "#F1E2E8"
WHITE = "#FFFFFF"
GREEN = "#A8BDA5"

LAVENDER = "#E9E1F5"
PEACH = "#F9E3D5"
SAGE = "#DCE8D8"


# ==========================================
# APPLICATION DESIGN
# ==========================================

APP_STYLE = f"""
* {{
    font-family: 'Segoe UI', Arial;
    font-size: 10pt;
}}

QWidget {{
    color: {DARK};
}}

QMainWindow, QDialog {{
    background: {PALE};
}}

QLabel#brand {{
    color: #C98FA5;
    font-size: 25pt;
    font-weight: bold;
    letter-spacing: 3px;
}}

QLabel#tagline {{
    color: {MUTED};
    font-size: 9pt;
    letter-spacing: 1px;
}}

QLabel#pageTitle {{
    color: {DARK};
    font-size: 20pt;
    font-weight: bold;
}}

QLabel#sectionTitle {{
    color: #9D7185;
    font-size: 12pt;
    font-weight: bold;
}}

QLabel#muted {{
    color: {MUTED};
}}

QLabel#total {{
    color: #C98FA5;
    font-size: 23pt;
    font-weight: bold;
}}

QFrame#hero {{
    background: #F8E9EF;
    border: 1px solid #F0DCE5;
    border-radius: 20px;
}}

QFrame#card {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 18px;
}}

QPushButton {{
    background: {PINK};
    color: #604653;
    border: none;
    border-radius: 12px;
    padding: 11px 18px;
    font-weight: bold;
}}

QPushButton:hover {{
    background: #DFA6BA;
}}

QPushButton:pressed {{
    background: #D393AA;
}}

QPushButton#secondary {{
    background: #EAE3F3;
    color: #766384;
    border: 1px solid #DED3EC;
}}

QPushButton#secondary:hover {{
    background: #DED3EC;
}}

QPushButton#greenButton {{
    background: {SAGE};
    color: #55705A;
}}

QLineEdit, QSpinBox, QComboBox, QTextEdit {{
    background: #FFFEFD;
    border: 1px solid #EADCE3;
    border-radius: 11px;
    padding: 10px;
    selection-background-color: #E8B8C8;
}}

QLineEdit:focus,
QSpinBox:focus,
QComboBox:focus,
QTextEdit:focus {{
    border: 1px solid #D9A2B7;
}}

QTabWidget::pane {{
    background: white;
    border: 1px solid {BORDER};
    border-radius: 15px;
}}

QTabBar::tab {{
    background: #F2EAF5;
    color: #806B8A;
    padding: 12px 22px;
    margin-right: 5px;
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    font-weight: bold;
}}

QTabBar::tab:selected {{
    background: #E8B8C8;
    color: #604653;
}}

QTableWidget {{
    background: white;
    alternate-background-color: #FFF8FA;
    border: 1px solid {BORDER};
    border-radius: 12px;
    gridline-color: #F5EAF0;
    selection-background-color: #F5E5EC;
    selection-color: {DARK};
}}

QHeaderView::section {{
    background: #F8EDF1;
    color: #806474;
    padding: 12px;
    border: none;
    font-weight: bold;
}}

QCheckBox {{
    spacing: 9px;
    font-weight: bold;
}}

QCheckBox::indicator {{
    width: 17px;
    height: 17px;
}}

QScrollBar:vertical {{
    background: #FFF5F8;
    width: 10px;
    border-radius: 5px;
}}

QScrollBar::handle:vertical {{
    background: #E8B8C8;
    border-radius: 5px;
    min-height: 25px;
}}
"""


# ==========================================
# REUSABLE DESIGN FUNCTIONS
# ==========================================

def make_card(title=None):

    frame = QFrame()
    frame.setObjectName("card")

    layout = QVBoxLayout(frame)
    layout.setContentsMargins(18, 18, 18, 18)
    layout.setSpacing(12)

    if title:
        label = QLabel(title)
        label.setObjectName("sectionTitle")
        layout.addWidget(label)

    return frame, layout


def make_table(headers):

    table = QTableWidget(0, len(headers))

    table.setHorizontalHeaderLabels(headers)

    table.horizontalHeader().setSectionResizeMode(
        QHeaderView.Stretch
    )

    table.setSelectionBehavior(
        QAbstractItemView.SelectRows
    )

    table.setSelectionMode(
        QAbstractItemView.SingleSelection
    )

    table.setEditTriggers(
        QAbstractItemView.NoEditTriggers
    )

    table.verticalHeader().setVisible(False)
    table.setAlternatingRowColors(True)
    table.setMinimumHeight(190)

    return table


# ==========================================
# CUSTOMER REGISTRATION
# ==========================================

class RegisterDialog(QDialog):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setWindowTitle("Bloomscape | Create Account")
        self.setMinimumWidth(460)
        self.setStyleSheet(APP_STYLE)

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 26, 28, 26)

        brand = QLabel("BLOOMSCAPE")
        brand.setObjectName("brand")
        brand.setAlignment(Qt.AlignCenter)

        subtitle = QLabel(
            "Create an account and let every moment bloom."
        )
        subtitle.setObjectName("tagline")
        subtitle.setAlignment(Qt.AlignCenter)

        flower = QLabel("✿   ❀   ✿")
        flower.setAlignment(Qt.AlignCenter)
        flower.setStyleSheet(
            "font-size: 25pt; color: #C98FA5;"
        )

        root.addWidget(flower)
        root.addWidget(brand)
        root.addWidget(subtitle)
        root.addSpacing(15)

        form = QFormLayout()
        form.setSpacing(12)

        self.name = QLineEdit()
        self.name.setPlaceholderText("Your full name")

        self.email = QLineEdit()
        self.email.setPlaceholderText("name@example.com")

        self.phone = QLineEdit()
        self.phone.setPlaceholderText("09XXXXXXXXX")

        self.address = QTextEdit()
        self.address.setPlaceholderText(
            "House number, street, barangay, city"
        )
        self.address.setFixedHeight(70)

        self.password = QLineEdit()
        self.password.setPlaceholderText(
            "At least 8 characters"
        )
        self.password.setEchoMode(QLineEdit.Password)

        self.confirm = QLineEdit()
        self.confirm.setPlaceholderText(
            "Re-enter your password"
        )
        self.confirm.setEchoMode(QLineEdit.Password)

        form.addRow("Full name", self.name)
        form.addRow("Email address", self.email)
        form.addRow("Contact number", self.phone)
        form.addRow("Delivery address", self.address)
        form.addRow("Password", self.password)
        form.addRow("Confirm password", self.confirm)

        root.addLayout(form)

        register_button = QPushButton(
            "Create My Account  ✿"
        )
        register_button.clicked.connect(self.register)

        root.addWidget(register_button)

        note = QLabel(
            "A little beauty, thoughtfully arranged."
        )
        note.setObjectName("muted")
        note.setAlignment(Qt.AlignCenter)

        root.addWidget(note)

    def register(self):

        name = self.name.text().strip()
        email = self.email.text().strip()
        phone = self.phone.text().strip()
        address = self.address.toPlainText().strip()
        password = self.password.text()

        if not all([
            name, email, phone, address,
            password, self.confirm.text()
        ]):
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please complete all fields."
            )
            return

        if "@" not in email or "." not in email.split("@")[-1]:
            QMessageBox.warning(
                self,
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        if len(password) < 8:
            QMessageBox.warning(
                self,
                "Weak Password",
                "Password must contain at least 8 characters."
            )
            return

        if password != self.confirm.text():
            QMessageBox.warning(
                self,
                "Password Mismatch",
                "The passwords do not match."
            )
            return

        print("REGISTER FUNCTION: Using customer.py")
        print("CUSTOMER NAME:", name)

        success, message = register_customer(
            name, email, phone, address, password
        )

        if success:

            QMessageBox.information(
                self,
                "Welcome to Bloomscape",
                message
            )

            self.accept()

        else:

            QMessageBox.warning(
                self,
                "Registration",
                message
            )


# ==========================================
# CUSTOMER LOGIN
# ==========================================

class LoginDialog(QDialog):

    def __init__(self):

        super().__init__()

        self.customer = None

        self.setWindowTitle(
            "Bloomscape | Customer Login"
        )

        self.setFixedSize(470, 530)
        self.setStyleSheet(APP_STYLE)

        root = QVBoxLayout(self)
        root.setContentsMargins(34, 32, 34, 30)
        root.setSpacing(12)

        hero = QFrame()
        hero.setObjectName("hero")

        hero_layout = QVBoxLayout(hero)
        hero_layout.setContentsMargins(20, 25, 20, 25)

        flower = QLabel("✿   ❀   ✿")
        flower.setAlignment(Qt.AlignCenter)
        flower.setStyleSheet(
            "font-size: 28pt; color: #C98FA5;"
        )

        brand = QLabel("BLOOMSCAPE")
        brand.setObjectName("brand")
        brand.setAlignment(Qt.AlignCenter)

        tagline = QLabel(
            "FLOWERS FOR EVERY LITTLE MOMENT"
        )
        tagline.setObjectName("tagline")
        tagline.setAlignment(Qt.AlignCenter)

        hero_layout.addWidget(flower)
        hero_layout.addWidget(brand)
        hero_layout.addWidget(tagline)

        root.addWidget(hero)

        heading = QLabel("Welcome back! 🌷")
        heading.setObjectName("pageTitle")
        heading.setAlignment(Qt.AlignCenter)

        hint = QLabel(
            "Sign in to explore our flower collection."
        )
        hint.setObjectName("muted")
        hint.setAlignment(Qt.AlignCenter)

        root.addWidget(heading)
        root.addWidget(hint)

        form = QFormLayout()
        form.setSpacing(12)

        self.email = QLineEdit()
        self.email.setPlaceholderText(
            "Enter your email address"
        )

        self.password = QLineEdit()
        self.password.setPlaceholderText(
            "Enter your password"
        )
        self.password.setEchoMode(QLineEdit.Password)

        form.addRow("Email", self.email)
        form.addRow("Password", self.password)

        root.addLayout(form)

        login_button = QPushButton("Sign In  →")
        login_button.setMinimumHeight(42)
        login_button.clicked.connect(self.login)

        register_button = QPushButton(
            "New to Bloomscape? Create an account"
        )
        register_button.setObjectName("secondary")
        register_button.clicked.connect(
            self.open_register
        )

        root.addWidget(login_button)
        root.addWidget(register_button)

        root.addStretch()

        footer = QLabel(
            "Made with love, just like every bouquet. ♡"
        )
        footer.setObjectName("muted")
        footer.setAlignment(Qt.AlignCenter)

        root.addWidget(footer)

    def open_register(self):

        RegisterDialog(self).exec_()

    def login(self):

        if not self.email.text().strip() or not self.password.text():

            QMessageBox.warning(
                self,
                "Missing Information",
                "Enter your email and password."
            )
            return

        customer, message = login_customer(
            self.email.text(),
            self.password.text()
        )

        if customer:

            self.customer = customer
            self.accept()

        else:

            QMessageBox.warning(
                self,
                "Sign In Failed",
                message
            )


# ==========================================
# MAIN BLOOMSCAPE WINDOW
# ==========================================

class MainWindow(QMainWindow):

    def __init__(self, customer):

        super().__init__()

        self.customer = customer
        self.cart = {}

        self.setWindowTitle(
            "Bloomscape | Flower Boutique"
        )

        self.resize(1280, 850)
        self.setMinimumSize(1050, 700)

        central = QWidget()
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        # TOP HEADER

        top = QHBoxLayout()

        brand_box = QVBoxLayout()

        brand = QLabel("BLOOMSCAPE")
        brand.setObjectName("brand")
        brand.setStyleSheet("font-size: 21pt;")

        tagline = QLabel(
            "FLOWER BOUTIQUE  /  CUSTOMER PORTAL"
        )
        tagline.setObjectName("tagline")

        brand_box.addWidget(brand)
        brand_box.addWidget(tagline)

        top.addLayout(brand_box)
        top.addStretch()

        welcome_box = QVBoxLayout()

        welcome = QLabel(
            f"Hello, {customer['full_name']}! ✿"
        )
        welcome.setStyleSheet(
            f"font-size: 12pt; font-weight: bold; color: {DARK};"
        )
        welcome.setAlignment(Qt.AlignRight)

        shop_label = QLabel(
            "Bloomscape • Main Flower Studio"
        )
        shop_label.setObjectName("muted")
        shop_label.setAlignment(Qt.AlignRight)

        welcome_box.addWidget(welcome)
        welcome_box.addWidget(shop_label)

        top.addLayout(welcome_box)

        logout_button = QPushButton("Log Out")
        logout_button.setObjectName("secondary")
        logout_button.clicked.connect(self.logout)

        top.addWidget(logout_button)

        root.addLayout(top)

        # HERO BANNER

        hero = QFrame()
        hero.setObjectName("hero")

        hero_layout = QHBoxLayout(hero)
        hero_layout.setContentsMargins(24, 18, 24, 18)

        hero_text = QVBoxLayout()

        hero_title = QLabel(
            "Make someone's day bloom. 🌷"
        )
        hero_title.setStyleSheet(
            f"font-size: 20pt; font-weight: bold; color: {DARK};"
        )

        hero_subtitle = QLabel(
            "Choose your favorite flowers and create "
            "something beautiful."
        )
        hero_subtitle.setObjectName("muted")

        hero_text.addWidget(hero_title)
        hero_text.addWidget(hero_subtitle)

        hero_layout.addLayout(hero_text)
        hero_layout.addStretch()

        hero_flower = QLabel("❀  ✿  ❀")
        hero_flower.setStyleSheet(
            "font-size: 30pt; color: #C98FA5;"
        )

        hero_layout.addWidget(hero_flower)

        root.addWidget(hero)

        # MAIN TABS

        self.tabs = QTabWidget()
        root.addWidget(self.tabs)

        self.build_shop_tab()
        self.build_orders_tab()

        self.refresh_inventory()
        self.refresh_orders()

    # ======================================
    # SHOP TAB
    # ======================================

    def build_shop_tab(self):

        tab = QWidget()

        layout = QVBoxLayout(tab)
        layout.setContentsMargins(16, 18, 16, 16)
        layout.setSpacing(14)

        intro = QHBoxLayout()

        title = QLabel("The Flower Collection")
        title.setObjectName("pageTitle")

        intro.addWidget(title)
        intro.addStretch()

        stock_note = QLabel(
            "Fresh stems • Updated stock"
        )
        stock_note.setObjectName("muted")

        intro.addWidget(stock_note)

        layout.addLayout(intro)

        # INVENTORY CARD

        inventory_card, inv_layout = make_card(
            "AVAILABLE FLOWERS"
        )

        # INVENTORY CARD

        inventory_card, inv_layout = make_card(
            "AVAILABLE FLOWERS"
        )

        # SEARCH BAR
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "🔍 Search flowers by name or code..."
        )
        self.search_input.setMinimumHeight(42)
        self.search_input.textChanged.connect(
            self.search_flowers
        )

        inv_layout.addWidget(self.search_input)

        self.inventory_table = make_table([
            "Flower Code",
            "Flower Name",
            "Available Stock",
            "Price"
        ])

        self.inventory_table = make_table([
            "Flower Code",
            "Flower Name",
            "Available Stock",
            "Price"
        ])

        inv_layout.addWidget(self.inventory_table)

        add_row = QHBoxLayout()

        self.quantity_spin = QSpinBox()
        self.quantity_spin.setRange(1, 999)
        self.quantity_spin.setValue(1)
        self.quantity_spin.setFixedWidth(90)

        add_button = QPushButton(
            "＋  Add Selected Flower"
        )
        add_button.clicked.connect(
            self.add_selected_flower
        )

        refresh_button = QPushButton(
            "Refresh Stock"
        )
        refresh_button.setObjectName("secondary")
        refresh_button.clicked.connect(
            self.refresh_inventory
        )

        add_row.addWidget(QLabel("Quantity"))
        add_row.addWidget(self.quantity_spin)
        add_row.addWidget(add_button)
        add_row.addStretch()
        add_row.addWidget(refresh_button)

        inv_layout.addLayout(add_row)

        layout.addWidget(inventory_card, 3)

        # LOWER SECTION

        lower = QHBoxLayout()
        lower.setSpacing(14)

        # CART CARD

        cart_card, cart_layout = make_card(
            "YOUR FLOWER SELECTION"
        )

        self.cart_table = make_table([
            "Code",
            "Flower",
            "Quantity",
            "Unit Price"
        ])

        cart_layout.addWidget(self.cart_table)

        cart_actions = QHBoxLayout()

        remove_button = QPushButton(
            "Remove Selected"
        )
        remove_button.setObjectName("secondary")
        remove_button.clicked.connect(
            self.remove_cart_item
        )

        clear_button = QPushButton(
            "Clear Selection"
        )
        clear_button.setObjectName("secondary")
        clear_button.clicked.connect(
            self.clear_cart
        )

        cart_actions.addWidget(remove_button)
        cart_actions.addWidget(clear_button)

        cart_layout.addLayout(cart_actions)

        lower.addWidget(cart_card, 3)

        # CHECKOUT CARD

        checkout_card, checkout_layout = make_card(
            "BOUQUET & CHECKOUT"
        )

        self.bouquet_check = QCheckBox(
            "Arrange my flowers as a bouquet"
        )
        self.bouquet_check.stateChanged.connect(
            self.update_total
        )

        checkout_layout.addWidget(
            self.bouquet_check
        )

        fee_note = QLabel(
            "Labor fee: ₱50.00  |  Wrapper fee: ₱30.00"
        )
        fee_note.setObjectName("muted")

        checkout_layout.addWidget(fee_note)

        self.address_input = QTextEdit()
        self.address_input.setPlaceholderText(
            "Enter your complete delivery address"
        )
        self.address_input.setFixedHeight(65)
        self.address_input.setPlainText(
            self.customer["delivery_address"]
        )

        checkout_layout.addWidget(
            QLabel("Delivery Address")
        )
        checkout_layout.addWidget(
            self.address_input
        )

        self.payment_combo = QComboBox()
        self.payment_combo.addItems([
            "Cash",
            "Card",
            "GCash"
        ])

        checkout_layout.addWidget(
            QLabel("Payment Method")
        )
        checkout_layout.addWidget(
            self.payment_combo
        )

        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setStyleSheet(
            "color: #F1E2E8;"
        )

        checkout_layout.addWidget(divider)

        self.subtotal_label = QLabel(
            "Subtotal: ₱0.00"
        )

        self.fees_label = QLabel(
            "Bouquet fees: ₱0.00"
        )

        total_caption = QLabel("ORDER TOTAL")
        total_caption.setObjectName("muted")

        self.total_label = QLabel("₱0.00")
        self.total_label.setObjectName("total")

        self.down_label = QLabel(
            "50% Down Payment: ₱0.00"
        )

        self.balance_label = QLabel(
            "Remaining Balance: ₱0.00"
        )

        self.subtotal_label.setObjectName("muted")
        self.fees_label.setObjectName("muted")

        checkout_layout.addWidget(
            self.subtotal_label
        )
        checkout_layout.addWidget(
            self.fees_label
        )
        checkout_layout.addWidget(total_caption)
        checkout_layout.addWidget(
            self.total_label
        )
        checkout_layout.addWidget(
            self.down_label
        )
        checkout_layout.addWidget(
            self.balance_label
        )

        place_button = QPushButton(
            "Place My Order  →"
        )
        place_button.setMinimumHeight(44)
        place_button.clicked.connect(
            self.place_order
        )

        checkout_layout.addWidget(place_button)

        lower.addWidget(checkout_card, 2)

        layout.addLayout(lower, 4)

        self.tabs.addTab(
            tab,
            "  Shop Flowers  "
        )

    # ======================================
    # ORDER HISTORY TAB
    # ======================================

    def build_orders_tab(self):

        tab = QWidget()

        layout = QVBoxLayout(tab)
        layout.setContentsMargins(18, 20, 18, 18)
        layout.setSpacing(14)

        title = QLabel("Your Orders")
        title.setObjectName("pageTitle")

        subtitle = QLabel(
            "View your purchases and manage pending orders."
        )
        subtitle.setObjectName("muted")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        card, card_layout = make_card(
            "ORDER HISTORY"
        )

        self.orders_table = make_table([
            "Order #",
            "Date",
            "Total",
            "Down Payment",
            "Balance",
            "Payment",
            "Payment Status",
            "Order Status"
        ])

        card_layout.addWidget(
            self.orders_table
        )

        buttons = QHBoxLayout()

        refresh_button = QPushButton(
            "Refresh Orders"
        )
        refresh_button.setObjectName("secondary")
        refresh_button.clicked.connect(
            self.refresh_orders
        )

        cancel_button = QPushButton(
            "Cancel Selected Order"
        )
        cancel_button.clicked.connect(
            self.cancel_selected_order
        )

        buttons.addWidget(refresh_button)
        buttons.addStretch()
        buttons.addWidget(cancel_button)

        card_layout.addLayout(buttons)

        layout.addWidget(card)

        self.tabs.addTab(
            tab,
            "  My Orders  "
        )

    # ======================================
    # REFRESH INVENTORY
    # ======================================

    def refresh_inventory(self):

        flowers = get_all_flowers()

        search_text = self.search_input.text().strip().lower()

        filtered_flowers = [
            flower for flower in flowers
            if search_text in flower["name"].lower()
            or search_text in flower["code"].lower()
        ]

        self.inventory_table.setRowCount(
            len(filtered_flowers)
        )

        for row, flower in enumerate(filtered_flowers):

            values = [
                flower["code"],
                flower["name"],
                str(flower["quantity"]),
                f"₱{float(flower['price']):.2f}"
            ]

            for col, value in enumerate(values):

                item = QTableWidgetItem(value)

                if col == 2:

                    stock = int(flower["quantity"])

                    if stock <= 3:
                        item.setForeground(Qt.darkRed)

                    elif stock <= 5:
                        item.setForeground(Qt.darkYellow)

                self.inventory_table.setItem(
                    row, col, item
                )

        self.update_total()

    # ======================================
    # ADD FLOWER TO CART
    # ======================================

    def add_selected_flower(self):

        row = self.inventory_table.currentRow()

        if row < 0:

            QMessageBox.warning(
                self,
                "Select a Flower",
                "Please select a flower from the inventory."
            )
            return

        code = self.inventory_table.item(
            row, 0
        ).text()

        flower = get_flower_by_code(code)

        if not flower:

            QMessageBox.warning(
                self,
                "Unavailable",
                "Flower could not be found. Refresh the stock."
            )

            self.refresh_inventory()

            def search_flowers(self, text):

                self.refresh_inventory()
                
            return

        try:

            add_to_cart(
                self.cart,
                flower,
                self.quantity_spin.value()
            )

            self.refresh_cart()

        except ValueError as error:

            QMessageBox.warning(
                self,
                "Cannot Add Flower",
                str(error)
            )

    # ======================================
    # REFRESH CART
    # ======================================

    def refresh_cart(self):

        self.cart_table.setRowCount(
            len(self.cart)
        )

        for row, item in enumerate(
            self.cart.values()
        ):

            values = [
                item["code"],
                item["name"],
                str(item["quantity"]),
                f"₱{item['price']:.2f}"
            ]

            for col, value in enumerate(values):

                self.cart_table.setItem(
                    row,
                    col,
                    QTableWidgetItem(value)
                )

        self.update_total()

    # ======================================
    # REMOVE CART ITEM
    # ======================================

    def remove_cart_item(self):

        row = self.cart_table.currentRow()

        if row < 0:

            QMessageBox.warning(
                self,
                "Select an Item",
                "Select a flower from your cart."
            )
            return

        code = self.cart_table.item(
            row, 0
        ).text()

        self.cart.pop(code, None)

        self.refresh_cart()

    # ======================================
    # CLEAR CART
    # ======================================

    def clear_cart(self):

        if not self.cart:
            return

        answer = QMessageBox.question(
            self,
            "Clear Selection",
            "Remove all flowers from your cart?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            self.cart.clear()
            self.bouquet_check.setChecked(False)
            self.refresh_cart()

    # ======================================
    # CALCULATE TOTAL
    # ======================================

    def update_total(self):

        subtotal, labor, wrapper, total = (
            calculate_total(
                self.cart,
                self.bouquet_check.isChecked()
            )
        )

        down = round(total * 0.50, 2)
        balance = round(total - down, 2)

        self.subtotal_label.setText(
            f"Subtotal: ₱{subtotal:.2f}"
        )

        self.fees_label.setText(
            f"Bouquet Fees: Labor ₱{labor:.2f} "
            f"+ Wrapper ₱{wrapper:.2f}"
        )

        self.total_label.setText(
            f"₱{total:.2f}"
        )

        self.down_label.setText(
            f"50% Down Payment: ₱{down:.2f}"
        )

        self.balance_label.setText(
            f"Remaining Balance: ₱{balance:.2f}"
        )

    # ======================================
    # PLACE ORDER
    # ======================================

    def place_order(self):

        if not self.cart:

            QMessageBox.warning(
                self,
                "Empty Cart",
                "Add at least one flower before checkout."
            )
            return

        address = self.address_input.toPlainText().strip()

        if not address:

            QMessageBox.warning(
                self,
                "Missing Address",
                "Please enter your delivery address."
            )
            return

        items = [
            {
                "code": item["code"],
                "quantity": item["quantity"]
            }
            for item in self.cart.values()
        ]

        answer = QMessageBox.question(
            self,
            "Confirm Order",
            "Are you sure you want to place this order?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer != QMessageBox.Yes:
            return

        success, message, receipt = create_order(
            self.customer["customer_id"],
            items,
            address,
            self.bouquet_check.isChecked(),
            self.payment_combo.currentText()
        )

        if not success:

            QMessageBox.warning(
                self,
                "Order Not Placed",
                message
            )

            self.refresh_inventory()
            return

        # RECEIPT WINDOW

        dialog = QDialog(self)

        dialog.setWindowTitle(
            f"Bloomscape Receipt | Order #{receipt['order_id']}"
        )

        dialog.resize(540, 620)
        dialog.setStyleSheet(APP_STYLE)

        dialog_layout = QVBoxLayout(dialog)

        heading = QLabel(
            "Thank You For Your Order! ♡"
        )
        heading.setObjectName("pageTitle")

        dialog_layout.addWidget(heading)

        receipt_box = QTextEdit()
        receipt_box.setReadOnly(True)

        receipt_box.setPlainText(
            generate_receipt(
                receipt,
                self.customer
            )
        )

        receipt_box.setStyleSheet("""
            font-family: Consolas;
            font-size: 10pt;
            background: #FFFCFD;
        """)

        dialog_layout.addWidget(receipt_box)

        close_button = QPushButton("Done")
        close_button.clicked.connect(
            dialog.accept
        )

        dialog_layout.addWidget(close_button)

        dialog.exec_()

        # RESET CART

        self.cart.clear()

        self.bouquet_check.setChecked(False)

        self.refresh_cart()
        self.refresh_inventory()
        self.refresh_orders()

        self.tabs.setCurrentIndex(1)

    # ======================================
    # REFRESH ORDER HISTORY
    # ======================================

    def refresh_orders(self):

        orders = get_customer_orders(
            self.customer["customer_id"]
        )

        self.orders_table.setRowCount(
            len(orders)
        )

        for row, order in enumerate(orders):

            values = [
                str(order["order_id"]),
                str(order["order_date"]),
                f"₱{float(order['total_amount']):.2f}",
                f"₱{float(order['down_payment']):.2f}",
                f"₱{float(order['remaining_balance']):.2f}",
                order["payment_method"],
                order["payment_status"],
                order["order_status"]
            ]

            for col, value in enumerate(values):

                item = QTableWidgetItem(value)

                if col == 7:

                    if value == "Cancelled":
                        item.setForeground(Qt.darkRed)

                    elif value == "Pending":
                        item.setForeground(Qt.darkGreen)

                self.orders_table.setItem(
                    row, col, item
                )

    # ======================================
    # CANCEL ORDER
    # ======================================

    def cancel_selected_order(self):

        row = self.orders_table.currentRow()

        if row < 0:

            QMessageBox.warning(
                self,
                "Select an Order",
                "Please select an order to cancel."
            )
            return

        order_id = int(
            self.orders_table.item(row, 0).text()
        )

        answer = QMessageBox.question(
            self,
            "Confirm Cancellation",
            f"Are you sure you want to cancel order #{order_id}?\n"
            "The flower stock will be restored.",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer != QMessageBox.Yes:
            return

        success, message = cancel_order(
            order_id,
            self.customer["customer_id"]
        )

        if success:

            QMessageBox.information(
                self,
                "Order Cancelled",
                message
            )

        else:

            QMessageBox.warning(
                self,
                "Cannot Cancel Order",
                message
            )

        self.refresh_orders()
        self.refresh_inventory()

    # ======================================
    # LOG OUT
    # ======================================

    def logout(self):

        answer = QMessageBox.question(
            self,
            "Log Out",
            "Are you sure you want to log out?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:
            self.close()


# ==========================================
# RUN BLOOMSCAPE APPLICATION
# ==========================================

def main():

    app = QApplication(sys.argv)

    app.setStyle("Fusion")
    app.setStyleSheet(APP_STYLE)

    if not test_connection():

        QMessageBox.critical(
            None,
            "Database Error",
            "Could not open the Bloomscape SQLite database."
        )

        return

    login_dialog = LoginDialog()

    if login_dialog.exec_() == QDialog.Accepted:

        if login_dialog.customer:

            window = MainWindow(
                login_dialog.customer
            )

            window.show()

            sys.exit(app.exec_())


if __name__ == "__main__":
    main()
