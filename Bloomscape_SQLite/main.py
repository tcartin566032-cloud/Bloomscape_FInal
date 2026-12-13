import os
from PyQt5.QtGui import QPixmap
import sys
from pathlib import Path
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QVBoxLayout, QHBoxLayout,
    QGridLayout, QFormLayout, QLabel, QLineEdit, QPushButton, QMessageBox,
    QTableWidget, QTableWidgetItem, QSpinBox, QCheckBox, QComboBox,
    QTextEdit, QHeaderView, QAbstractItemView, QFrame, QTabWidget,
    QScrollArea, QStackedWidget, QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap

from database import test_connection
from customer import register_customer, login_customer
from inventory import get_all_flowers, get_flower_by_code
from flower_shop import add_to_cart, calculate_total, generate_receipt
from orders import create_order, get_customer_orders, cancel_order


# ============================================================
# BLOOMSCAPE PALETTE
# ============================================================
PINK = "#E8B8C8"
PINK_DARK = "#C98FA5"
PINK_LIGHT = "#F8E9EF"
DARK = "#62505A"
MUTED = "#927F89"
PALE = "#FFF9F7"
WHITE = "#FFFFFF"
GREEN = "#A8BDA5"
GREEN_DARK = "#55705A"
SAGE = "#DCE8D8"
LAVENDER = "#E9E1F5"
PEACH = "#F9E3D5"
BORDER = "#F1E2E8"
INK = "#493D44"


APP_STYLE = f"""
* {{
     font-family: 'Segoe UI', Arial;
    font-size: 12pt;
}}
QWidget {{
    color: {DARK};
}}
QMainWindow, QDialog {{
    background: {PALE};
}}
QLabel {{
    background: transparent;
}}
QLabel#brand {{
    color: {PINK_DARK};
    font-size: 22pt;
    font-weight: 800;
    letter-spacing: 2px;
}}
QLabel#tagline {{
    color: {MUTED};
    font-size: 10pt;
    letter-spacing: 1px;
}}
QLabel#pageTitle {{
    color: {DARK};
    font-size: 22pt;
    font-weight: 800;
}}
QLabel#sectionTitle {{
    color: {DARK};
    font-size: 14pt;
    font-weight: 750;
}}
QLabel#muted {{
    color: {MUTED};
    font-size: 11pt;
}}
QLabel#price {{
    color: #548260;
    font-size: 13pt;
    font-weight: 800;
}}
QLabel#total {{
    color: {PINK_DARK};
    font-size: 25pt;
    font-weight: 800;
}}
QLabel#productEmoji {{
    font-size: 42pt;
}}
QSpinBox {{
    min-height: 38px;
    font-size: 12pt;
    padding: 5px 8px;
}}
QTableWidget::item {{
    padding: 7px;
    font-size: 11pt;
}}
QHeaderView::section {{
    font-size: 11pt;
}}
QFrame#hero {{
    background: {PINK_LIGHT};
    border: 1px solid #F0DCE5;
    border-radius: 20px;
}}
QFrame#card, QFrame#productCard {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 17px;
}}
QFrame#productCard:hover {{
    border: 1px solid {PINK};
    background: #FFFCFD;
}}
QFrame#sidebar {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 20px;
}}
QFrame#checkoutPanel {{
    background: {WHITE};
    border: 1px solid {BORDER};
    border-radius: 20px;
}}
QPushButton {{
    background: {PINK};
    color: #604653;
    border: none;
    border-radius: 11px;
    padding: 10px 15px;
    font-weight: 700;
}}
QPushButton:hover {{
    background: #DFA6BA;
}}
QPushButton:pressed {{
    background: #D393AA;
}}
QPushButton#primaryButton {{
    background: #D99FB4;
    color: #FFFFFF;
    padding: 12px 16px;
}}
QPushButton#primaryButton:hover {{
    background: #C98FA5;
}}
QPushButton#secondary {{
    background: #F0EAF5;
    color: #766384;
    border: 1px solid #E3D9EC;
}}
QPushButton#secondary:hover {{
    background: #E6DDEF;
}}
QPushButton#greenButton {{
    background: {SAGE};
    color: {GREEN_DARK};
}}
QPushButton#navButton {{
    background: transparent;
    color: {MUTED};
    text-align: left;
    padding: 12px 14px;
    border-radius: 12px;
    font-weight: 700;
}}
QPushButton#navButton:hover {{
    background: #FFF2F6;
    color: {DARK};
}}
QPushButton#navButton:checked {{
    background: {PINK_LIGHT};
    color: #9C637A;
    border: 1px solid #F0DCE5;
}}
QPushButton#categoryButton {{
    font-size: 10pt;
    min-height: 40px;
    background: #F7F2F5;
    color: {MUTED};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 9px 13px;
}}
QPushButton#categoryButton:checked {{
    background: {SAGE};
    color: {GREEN_DARK};
    border: 1px solid #C8D9C5;
}}
QLineEdit, QSpinBox, QComboBox, QTextEdit {{
    background: #FFFEFD;
    color: {INK};
    border: 1px solid #EADCE3;
    border-radius: 10px;
    padding: 9px;
    selection-background-color: {PINK};
}}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus, QTextEdit:focus {{
    border: 1px solid {PINK_DARK};
}}
QComboBox QAbstractItemView {{
    background: white;
    color: {INK};
    selection-background-color: {PINK_LIGHT};
}}
QTableWidget {{
    background: white;
    alternate-background-color: #FFF8FA;
    color: {INK};
    border: 1px solid {BORDER};
    border-radius: 12px;
    gridline-color: #F5EAF0;
    selection-background-color: #F5E5EC;
    selection-color: {DARK};
}}
QHeaderView::section {{
    background: #F8EDF1;
    color: #765D6A;
    padding: 11px 8px;
    border: none;
    font-weight: 750;
}}
QCheckBox {{
    color: {DARK};
    spacing: 8px;
    font-weight: 650;
}}
QScrollArea {{
    border: none;
    background: transparent;
}}
QScrollBar:vertical {{
    background: #FFF5F8;
    width: 9px;
    border-radius: 4px;
}}
QScrollBar::handle:vertical {{
    background: {PINK};
    border-radius: 4px;
    min-height: 25px;
}}
QScrollBar:horizontal {{
    background: #FFF5F8;
    height: 8px;
}}
"""


def make_card(title=None, object_name="card"):
    frame = QFrame()
    frame.setObjectName(object_name)
    layout = QVBoxLayout(frame)
    layout.setContentsMargins(17, 16, 17, 16)
    layout.setSpacing(11)
    if title:
        label = QLabel(title)
        label.setObjectName("sectionTitle")
        layout.addWidget(label)
    return frame, layout


def make_table(headers):
    table = QTableWidget(0, len(headers))
    table.setHorizontalHeaderLabels(headers)
    table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    table.setSelectionBehavior(QAbstractItemView.SelectRows)
    table.setSelectionMode(QAbstractItemView.SingleSelection)
    table.setEditTriggers(QAbstractItemView.NoEditTriggers)
    table.verticalHeader().setVisible(False)
    table.setAlternatingRowColors(True)
    table.setShowGrid(False)
    table.verticalHeader().setDefaultSectionSize(34)
    return table


def category_for(name):
    text = name.lower()
    if "wrapper" in text or "kraft" in text:
        return "Wrappers"
    if any(word in text for word in ("baby", "statice", "aster", "limonium", "waxflower")):
        return "Fillers"
    if any(word in text for word in ("eucalyptus", "leather", "ruscus", "fern", "pittosporum")):
        return "Foliage"
    return "Main Flowers"


def flower_art(name):
    text = name.lower()
    if "rose" in text:
        return "🌹"
    if "tulip" in text:
        return "🌷"
    if "sunflower" in text:
        return "🌻"
    if "daisy" in text:
        return "🌼"
    if "lily" in text:
        return "💐"
    if "carnation" in text:
        return "🌺"
    if "baby" in text:
        return "🤍"
    if "statice" in text or "limonium" in text:
        return "💜"
    if "aster" in text or "waxflower" in text:
        return "🌸"
    if any(word in text for word in ("eucalyptus", "foliage", "fern", "leather", "ruscus", "pittosporum")):
        return "🌿"
    if "wrapper" in text or "kraft" in text:
        return "🎀"
    return "💐"


# ============================================================
# REGISTRATION
# ============================================================
class RegisterDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bloomscape | Create Account")
        self.setMinimumWidth(470)
        self.setStyleSheet(APP_STYLE)

        root = QVBoxLayout(self)
        root.setContentsMargins(30, 26, 30, 26)
        root.setSpacing(12)

        deco = QLabel("✿  ❀  ✿")
        deco.setAlignment(Qt.AlignCenter)
        deco.setStyleSheet(f"font-size: 25pt; color: {PINK_DARK};")
        root.addWidget(deco)

        brand = QLabel("BLOOMSCAPE")
        brand.setObjectName("brand")
        brand.setAlignment(Qt.AlignCenter)
        root.addWidget(brand)

        subtitle = QLabel("Create an account and let every moment bloom.")
        subtitle.setObjectName("tagline")
        subtitle.setAlignment(Qt.AlignCenter)
        root.addWidget(subtitle)

        form = QFormLayout()
        form.setSpacing(11)

        self.name = QLineEdit()
        self.name.setPlaceholderText("Your full name")
        self.email = QLineEdit()
        self.email.setPlaceholderText("name@example.com")
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("09XXXXXXXXX")
        self.address = QTextEdit()
        self.address.setPlaceholderText("House number, street, barangay, city")
        self.address.setFixedHeight(70)
        self.password = QLineEdit()
        self.password.setPlaceholderText("At least 8 characters")
        self.password.setEchoMode(QLineEdit.Password)
        self.confirm = QLineEdit()
        self.confirm.setPlaceholderText("Re-enter your password")
        self.confirm.setEchoMode(QLineEdit.Password)

        form.addRow("Full name", self.name)
        form.addRow("Email address", self.email)
        form.addRow("Contact number", self.phone)
        form.addRow("Delivery address", self.address)
        form.addRow("Password", self.password)
        form.addRow("Confirm password", self.confirm)
        root.addLayout(form)

        button = QPushButton("Create My Account  ✿")
        button.setObjectName("primaryButton")
        button.clicked.connect(self.register)
        root.addWidget(button)

    def register(self):
        name = self.name.text().strip()
        email = self.email.text().strip()
        phone = self.phone.text().strip()
        address = self.address.toPlainText().strip()
        password = self.password.text()

        if not all([name, email, phone, address, password, self.confirm.text()]):
            QMessageBox.warning(self, "Missing Information", "Please complete all fields.")
            return
        if "@" not in email or "." not in email.split("@")[-1]:
            QMessageBox.warning(self, "Invalid Email", "Please enter a valid email address.")
            return
        if len(password) < 8:
            QMessageBox.warning(self, "Weak Password", "Password must contain at least 8 characters.")
            return
        if password != self.confirm.text():
            QMessageBox.warning(self, "Password Mismatch", "The passwords do not match.")
            return

        success, message = register_customer(name, email, phone, address, password)
        if success:
            QMessageBox.information(self, "Welcome to Bloomscape", message)
            self.accept()
        else:
            QMessageBox.warning(self, "Registration", message)


# ============================================================
# LOGIN
# ============================================================

class LoginDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.customer = None

        # Find an available flower image
        image_folder = Path(__file__).parent / "images"

        image_candidates = [
            "bloomscape_login_bouquet.webp",
            "tulips.png.jpg",
            "tulip.png.jpg",
            "rose.png.jpg",
        ]

        self.bouquet_pixmap = QPixmap()

        # LOAD BLOOMSCAPE LOGO IMAGE

        logo_path = (
            Path(__file__).parent
            / "images"
            / "bloomscape_logo.webp"
        )

        self.bouquet_pixmap = QPixmap(str(logo_path))

        if self.bouquet_pixmap.isNull():
            print("ERROR: Bloomscape logo image not found!")

        self.setWindowTitle("Bloomscape | Welcome")
        self.resize(1240, 860)
        self.setMinimumSize(1050, 740)

        self.setStyleSheet("""
            QDialog {
                background-color: #FFFCFB;
            }

            QLabel {
                color: #684B59;
                font-family: 'Segoe UI';
                background: transparent;
            }

            QLineEdit {
                background: transparent;
                border: none;
                color: #624C57;
                font-size: 12pt;
                padding: 5px;
            }

            QFrame#inputFrame {
                background: #FFFEFD;
                border: 1.5px solid #EBCBD7;
                border-radius: 14px;
            }

            QPushButton#signIn {
                background: #CD89A4;
                color: white;
                border: none;
                border-radius: 14px;
                font-size: 14pt;
                font-weight: bold;
            }

            QPushButton#signIn:hover {
                background: #B96F8E;
            }

            QPushButton#signIn:pressed {
                background: #A85F7E;
            }

            QPushButton#eyeButton {
                background: transparent;
                color: #947382;
                border: none;
                font-size: 17pt;
                padding: 3px;
            }

            QPushButton#registerButton {
                background: transparent;
                color: #CE829F;
                border: none;
                font-size: 12pt;
                font-weight: bold;
                padding: 5px;
            }

            QPushButton#registerButton:hover {
                color: #A95F7D;
            }
        """)

        # MAIN LAYOUT
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ==========================================
        # LEFT PANEL - FLOWER BOUQUET
        # ==========================================

        left_panel = QWidget()
        left_panel.setFixedWidth(560)
        left_panel.setStyleSheet("""
            background-color: #FCEEF2;
        """)

        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(0)

        # Decorative top text
        top_deco = QLabel("✧     ❀     ✧")
        top_deco.setAlignment(Qt.AlignCenter)
        top_deco.setFixedHeight(55)
        top_deco.setStyleSheet("""
            color: #D99BB1;
            font-size: 20pt;
        """)
        left_layout.addWidget(top_deco)

        # Bouquet image
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumHeight(400)

        if self.bouquet_pixmap.isNull():
            self.image_label.setText(
                "🌷  🌸  🌷\n\n"
                "A little beauty,\n"
                "a little happiness.\n\n"
                "Bloom with us."
            )
            self.image_label.setStyleSheet("""
                color: #A76F86;
                font-size: 23pt;
                font-weight: 600;
                background: #FCEEF2;
            """)

        left_layout.addWidget(self.image_label, 1)

        # Decorative footer
        quote_card = QFrame()
        quote_card.setStyleSheet("""
            background-color: #F8E2E9;
            border-radius: 18px;
        """)

        quote_layout = QVBoxLayout(quote_card)
        quote_layout.setContentsMargins(18, 12, 18, 12)

        quote = QLabel(
            "“Where every stem tells a story.”"
        )
        quote.setAlignment(Qt.AlignCenter)
        quote.setStyleSheet("""
            color: #806474;
            font-size: 12pt;
            font-style: italic;
        """)

        quote_layout.addWidget(quote)

        footer_deco = QLabel("✿     ❀     ✿")
        footer_deco.setAlignment(Qt.AlignCenter)
        footer_deco.setStyleSheet("""
            color: #D99BB1;
            font-size: 15pt;
        """)
        quote_layout.addWidget(footer_deco)

        left_layout.addWidget(quote_card)

        # Small bottom spacing
        left_layout.addSpacing(18)

        root.addWidget(left_panel)

        # ==========================================
        # RIGHT PANEL - LOGIN FORM
        # ==========================================

        right_panel = QWidget()
        right_panel.setStyleSheet("""
            background-color: #FFFCFB;
        """)

        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(48, 28, 48, 25)
        right_layout.setSpacing(0)

        right_layout.addStretch(1)

        # LOGO LEAVES
        leaf = QLabel("🌿")
        leaf.setAlignment(Qt.AlignCenter)
        leaf.setStyleSheet("""
            font-size: 39pt;
            color: #829E7D;
        """)
        right_layout.addWidget(leaf)

        right_layout.addSpacing(2)

        # BRAND NAME
        brand = QLabel("BLOOMSCAPE")
        brand.setAlignment(Qt.AlignCenter)
        brand.setStyleSheet("""
            font-family: Georgia;
            font-size: 29pt;
            font-weight: bold;
            letter-spacing: 2px;
            color: #684B59;
        """)
        right_layout.addWidget(brand)

        # TAGLINE
        tagline = QLabel("LITTLE FLOWER BOUTIQUE")
        tagline.setAlignment(Qt.AlignCenter)
        tagline.setStyleSheet("""
            font-size: 10pt;
            letter-spacing: 2px;
            color: #806474;
        """)
        right_layout.addWidget(tagline)

        # DECORATIVE DIVIDER
        decoration = QLabel("───────  ✿  ───────")
        decoration.setAlignment(Qt.AlignCenter)
        decoration.setStyleSheet("""
            color: #D99BB1;
            font-size: 16pt;
            padding: 10px;
        """)
        right_layout.addWidget(decoration)

        right_layout.addSpacing(8)

        # WELCOME
        heading = QLabel("Welcome Back!")
        heading.setAlignment(Qt.AlignCenter)
        heading.setStyleSheet("""
            font-size: 27pt;
            font-weight: bold;
            color: #684B59;
        """)
        right_layout.addWidget(heading)

        subtitle = QLabel(
            "Sign in to your account to continue"
        )
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("""
            font-size: 12pt;
            color: #927C87;
        """)
        right_layout.addWidget(subtitle)

        right_layout.addSpacing(24)

        # ==========================================
        # EMAIL FIELD
        # ==========================================

        email_label = QLabel("Email")
        email_label.setStyleSheet("""
            font-size: 12pt;
            font-weight: bold;
            color: #805D6C;
        """)
        right_layout.addWidget(email_label)
        right_layout.addSpacing(7)

        email_frame = QFrame()
        email_frame.setObjectName("inputFrame")
        email_frame.setFixedHeight(58)

        email_layout = QHBoxLayout(email_frame)
        email_layout.setContentsMargins(17, 4, 17, 4)
        email_layout.setSpacing(12)

        email_icon = QLabel("✉")
        email_icon.setStyleSheet("""
            color: #967585;
            font-size: 21pt;
        """)

        self.email = QLineEdit()
        self.email.setPlaceholderText("Enter your email")
        self.email.setMinimumHeight(40)

        email_layout.addWidget(email_icon)
        email_layout.addWidget(self.email, 1)

        right_layout.addWidget(email_frame)

        right_layout.addSpacing(19)

        # ==========================================
        # PASSWORD FIELD
        # ==========================================

        password_label = QLabel("Password")
        password_label.setStyleSheet("""
            font-size: 12pt;
            font-weight: bold;
            color: #805D6C;
        """)
        right_layout.addWidget(password_label)
        right_layout.addSpacing(7)

        password_frame = QFrame()
        password_frame.setObjectName("inputFrame")
        password_frame.setFixedHeight(58)

        password_layout = QHBoxLayout(password_frame)
        password_layout.setContentsMargins(17, 4, 12, 4)
        password_layout.setSpacing(12)

        password_icon = QLabel("♙")
        password_icon.setStyleSheet("""
            color: #967585;
            font-size: 21pt;
        """)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Enter your password")
        self.password.setEchoMode(QLineEdit.Password)
        self.password.setMinimumHeight(40)

        self.eye_button = QPushButton("◉")
        self.eye_button.setObjectName("eyeButton")
        self.eye_button.setFixedSize(38, 38)
        self.eye_button.clicked.connect(
            self.toggle_password
        )

        self.password.returnPressed.connect(self.login)

        password_layout.addWidget(password_icon)
        password_layout.addWidget(self.password, 1)
        password_layout.addWidget(self.eye_button)

        right_layout.addWidget(password_frame)

        # SIGN IN BUTTON

        right_layout.addSpacing(25)

        login_button = QPushButton("Sign In    →")
        login_button.setObjectName("signIn")

        login_button.setFixedSize(360, 52)

        login_button.setCursor(Qt.PointingHandCursor)

        login_button.setStyleSheet("""
            QPushButton {
                background-color: #CD89A4;
                color: white;
                border: none;
                border-radius: 14px;
                font-size: 15pt;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #B96F8E;
            }

            QPushButton:pressed {
                background-color: #A85F7E;
            }
        """)

        login_button.clicked.connect(self.login)

        right_layout.addWidget(
            login_button,
            alignment=Qt.AlignHCenter
        )

        right_layout.addSpacing(2)

        right_layout.addSpacing(2)

        # OR DIVIDER

        or_layout = QHBoxLayout()

        # ==========================================
        # SIGN IN BUTTON
        # ==========================================

        login_button = QPushButton("Sign In   →")
        login_button.setObjectName("signIn")
        login_button.setFixedSize(360, 52)
        login_button.clicked.connect(self.login)

        right_layout.addWidget(
            login_button,
            alignment=Qt.AlignHCenter
        )

        right_layout.addSpacing(22)

        # ==========================================
        # OR DIVIDER
        # ==========================================

        or_layout = QHBoxLayout()
        or_layout.setSpacing(15)

        line1 = QFrame()
        line1.setFrameShape(QFrame.HLine)
        line1.setStyleSheet("color: #E9C7D4;")

        or_label = QLabel("or")
        or_label.setStyleSheet("""
            color: #806474;
            font-size: 12pt;
        """)

        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        line2.setStyleSheet("color: #E9C7D4;")

        or_layout.addWidget(line1, 1)
        or_layout.addWidget(or_label)
        or_layout.addWidget(line2, 1)

        right_layout.addLayout(or_layout)

        right_layout.addSpacing(14)

        # ==========================================
        # REGISTER
        # ==========================================

        register_layout = QHBoxLayout()
        register_layout.setSpacing(5)
        register_layout.setAlignment(Qt.AlignCenter)

        register_text = QLabel(
            "Don't have an account?"
        )
        register_text.setStyleSheet("""
            color: #806474;
            font-size: 11pt;
        """)

        register_button = QPushButton("Register")
        register_button.setObjectName("registerButton")
        register_button.clicked.connect(
            self.open_register
        )

        register_layout.addWidget(register_text)
        register_layout.addWidget(register_button)

        right_layout.addLayout(register_layout)

        right_layout.addStretch(1)

        root.addWidget(right_panel, 1)

        # LOAD IMAGE
        self.update_bouquet_image()

    # ==============================================
    # IMAGE RESIZING
    # ==============================================

    def update_bouquet_image(self):

        if self.bouquet_pixmap.isNull():
            return

        width = self.image_label.width()
        height = self.image_label.height()

        if width <= 0 or height <= 0:
            return

        scaled = self.bouquet_pixmap.scaled(
        int(width * .95),
        int(height * 1),
        Qt.KeepAspectRatio,
        Qt.SmoothTransformation
        )

        self.image_label.setPixmap(scaled)

        x = max(0, (scaled.width() - width) // 2)
        y = max(0, (scaled.height() - height) // 2)

        self.image_label.setPixmap(
            scaled.copy(x, y, width, height)
        )

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update_bouquet_image()

    # ==============================================
    # SHOW / HIDE PASSWORD
    # ==============================================

    def toggle_password(self):

        if self.password.echoMode() == QLineEdit.Password:
            self.password.setEchoMode(QLineEdit.Normal)
            self.eye_button.setText("◎")
        else:
            self.password.setEchoMode(QLineEdit.Password)
            self.eye_button.setText("◉")

    # ==============================================
    # OPEN REGISTRATION
    # ==============================================

    def open_register(self):
        RegisterDialog(self).exec_()

    # ==============================================
    # LOGIN
    # ==============================================

    def login(self):

        email = self.email.text().strip()
        password = self.password.text()

        if not email or not password:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter your email and password."
            )
            return

        try:
            customer, message = login_customer(
                email,
                password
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

        except Exception as error:
            QMessageBox.critical(
                self,
                "Login Error",
                str(error)
            )

# ============================================================
# MAIN APPLICATION
# ============================================================
class MainWindow(QMainWindow):
    def __init__(self, customer):
        super().__init__()
        self.customer = customer
        self.cart = {}
        self.all_flowers = []
        self.active_category = "All"
        self.setWindowTitle("Bloomscape | Flower Boutique")
        self.resize(1450, 900)
        self.setMinimumSize(1120, 740)
        self.setStyleSheet(APP_STYLE)

        central = QWidget()
        self.setCentralWidget(central)
        outer = QHBoxLayout(central)
        outer.setContentsMargins(18, 18, 18, 18)
        outer.setSpacing(16)

        # LEFT NAVIGATION
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(300)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(14, 20, 14, 18)
        side.setSpacing(12)

        logo_icon = QLabel("❀")
        logo_icon.setAlignment(Qt.AlignCenter)
        logo_icon.setStyleSheet(
            f"background: {PINK_LIGHT}; color: {PINK_DARK}; "
            "font-size: 27pt; border-radius: 16px; padding: 8px;"
        )
        side.addWidget(logo_icon)

        brand = QLabel("BLOOMSCAPE")
        brand.setAlignment(Qt.AlignCenter)
        brand.setStyleSheet(f"color: {PINK_DARK}; font-size: 13pt; font-weight: 900;")
        side.addWidget(brand)
        tagline = QLabel("A LITTLE FLOWER BOUTIQUE")
        tagline.setObjectName("tagline")
        tagline.setAlignment(Qt.AlignCenter)
        side.addWidget(tagline)
        side.addSpacing(18)

        self.nav_shop = QPushButton("  ✿   Shop")
        self.nav_stock = QPushButton("  ▦   Inventory")
        self.nav_orders = QPushButton("  ◷   My Orders")
        self.nav_buttons = [self.nav_shop, self.nav_stock, self.nav_orders]
        for button in self.nav_buttons:
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.setMinimumHeight(50)
            side.addWidget(button)

        self.nav_shop.clicked.connect(lambda: self.show_page(0))
        self.nav_stock.clicked.connect(lambda: self.show_page(1))
        self.nav_orders.clicked.connect(lambda: self.show_page(2))
        side.addStretch()

        note = QLabel("“Where every stem\n tells a story.”")
        note.setAlignment(Qt.AlignCenter)
        note.setStyleSheet(
            f"background: {SAGE}; color: {GREEN_DARK}; "
            "border-radius: 14px; padding: 14px; font-style: italic;"
        )
        side.addWidget(note)

        logout = QPushButton("↪  Log Out")
        logout.setObjectName("secondary")
        logout.clicked.connect(self.logout)
        side.addWidget(logout)
        outer.addWidget(sidebar)

        # MAIN CONTENT
        content = QVBoxLayout()
        content.setSpacing(14)
        outer.addLayout(content, 1)

        header = QHBoxLayout()
        heading_box = QVBoxLayout()
        brand_line = QLabel("Good day, " + customer["full_name"].split()[0] + "!  🌷")
        brand_line.setObjectName("pageTitle")
        subtitle = QLabel("Let's find something beautiful today.")
        subtitle.setObjectName("muted")
        heading_box.addWidget(brand_line)
        heading_box.addWidget(subtitle)
        header.addLayout(heading_box)
        header.addStretch()

        profile = QLabel("♡  Bloomscape Customer")
        profile.setStyleSheet(
            f"background: {WHITE}; border: 1px solid {BORDER}; "
            "border-radius: 14px; padding: 10px 14px; font-weight: 700;"
        )
        header.addWidget(profile)
        content.addLayout(header)

        hero = QFrame()
        hero.setObjectName("hero")
        hero_layout = QHBoxLayout(hero)
        hero_layout.setContentsMargins(22, 15, 22, 15)
        hero_text = QVBoxLayout()
        hero_title = QLabel("Make someone's day bloom. 🌸")
        hero_title.setStyleSheet(f"font-size: 18pt; font-weight: 800; color: {DARK};")
        hero_sub = QLabel("Pick your favorite stems and create a little happiness.")
        hero_sub.setObjectName("muted")
        hero_text.addWidget(hero_title)
        hero_text.addWidget(hero_sub)
        hero_layout.addLayout(hero_text)
        hero_layout.addStretch()
        flourish = QLabel("❀   ✿   ❀")
        flourish.setStyleSheet(f"font-size: 25pt; color: {PINK_DARK};")
        hero_layout.addWidget(flourish)
        content.addWidget(hero)

        self.pages = QStackedWidget()
        content.addWidget(self.pages, 1)
        self.build_shop_page()
        self.build_inventory_page()
        self.build_orders_page()

        self.show_page(0)
        self.refresh_inventory()
        self.refresh_orders()

    # ---------------- SHOP PAGE ----------------
    def build_shop_page(self):
        page = QWidget()
        root = QHBoxLayout(page)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(20)

        # Catalog side
        catalog = QVBoxLayout()
        catalog.setSpacing(17)
        toolbar = QHBoxLayout()
        title = QLabel("Explore the Collection")
        title.setObjectName("sectionTitle")
        toolbar.addWidget(title)
        toolbar.addStretch()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("⌕  Search flowers...")
        self.search_input.setFixedWidth(300)
        self.search_input.textChanged.connect(self.render_products)
        toolbar.addWidget(self.search_input)
        catalog.addLayout(toolbar)

        category_row = QHBoxLayout()
        category_row.setSpacing(7)
        self.category_buttons = {}
        categories = [
            ("All", "✿  All"),
            ("Main Flowers", "🌷  Main Flowers"),
            ("Fillers", "❀  Fillers"),
            ("Foliage", "🌿  Foliage"),
            ("Wrappers", "🎀  Wrappers")
        ]
        for key, label in categories:
            button = QPushButton(label)
            button.setObjectName("categoryButton")
            button.setCheckable(True)
            button.setChecked(key == "All")
            button.clicked.connect(lambda checked=False, value=key: self.set_category(value))
            self.category_buttons[key] = button
            category_row.addWidget(button)
        catalog.addLayout(category_row)

        self.result_label = QLabel("Fresh picks, just for you")
        self.result_label.setObjectName("muted")
        catalog.addWidget(self.result_label)

        self.product_scroll = QScrollArea()
        self.product_scroll.setWidgetResizable(True)
        self.product_container = QWidget()
        self.product_grid = QGridLayout(self.product_container)
        self.product_grid.setContentsMargins(5, 5, 12, 12)
        self.product_grid.setHorizontalSpacing(17)
        self.product_grid.setVerticalSpacing(18)
        self.product_scroll.setWidget(self.product_container)
        catalog.addWidget(self.product_scroll, 1)

        root.addLayout(catalog, 7)

        # Current order panel
        checkout = QFrame()
        checkout.setObjectName("checkoutPanel")
        checkout.setFixedWidth(450)
        checkout_outer = QVBoxLayout(checkout)
        checkout_outer.setContentsMargins(5, 5, 5, 5)
        checkout_scroll = QScrollArea()
        checkout_scroll.setWidgetResizable(True)
        checkout_scroll.setFrameShape(QFrame.NoFrame)
        checkout_body = QWidget()
        check = QVBoxLayout(checkout_body)
        check.setContentsMargins(18, 18, 18, 18)
        check.setSpacing(16)
        checkout_scroll.setWidget(checkout_body)
        checkout_outer.addWidget(checkout_scroll)

        order_head = QHBoxLayout()
        order_title = QLabel("Current Order")
        order_title.setObjectName("sectionTitle")
        order_head.addWidget(order_title)
        order_head.addStretch()
        self.cart_count_label = QLabel("0 items")
        self.cart_count_label.setObjectName("muted")
        order_head.addWidget(self.cart_count_label)
        check.addLayout(order_head)

        floral_line = QLabel("✿  Your little bundle of happiness")
        floral_line.setStyleSheet(f"color: {PINK_DARK}; font-weight: 650;")
        check.addWidget(floral_line)

        self.cart_table = make_table(["Flower", "Qty", "Price"])
        self.cart_table.setMinimumHeight(165)
        self.cart_table.setMaximumHeight(245)
        self.cart_table.setColumnWidth(1, 48)
        check.addWidget(self.cart_table)

        cart_buttons = QHBoxLayout()
        cart_buttons.setSpacing(9)
        remove = QPushButton("Remove Selected")
        remove.setObjectName("secondary")
        remove.clicked.connect(self.remove_cart_item)
        clear = QPushButton("Clear Order")
        clear.setObjectName("secondary")
        clear.clicked.connect(self.clear_cart)
        cart_buttons.addWidget(remove)
        cart_buttons.addWidget(clear)
        check.addLayout(cart_buttons)

        divider = QFrame()
        divider.setFrameShape(QFrame.HLine)
        divider.setStyleSheet(f"color: {BORDER};")
        check.addWidget(divider)

        self.bouquet_check = QCheckBox("Arrange as a bouquet")
        self.bouquet_check.stateChanged.connect(self.update_total)
        check.addWidget(self.bouquet_check)
        fee = QLabel("Includes ₱50 arrangement + ₱30 wrapper")
        fee.setObjectName("muted")
        fee.setWordWrap(True)
        check.addWidget(fee)

        address_label = QLabel("Delivery Address")
        address_label.setObjectName("sectionTitle")
        check.addWidget(address_label)
        self.address_input = QTextEdit()
        self.address_input.setPlaceholderText("Enter your complete delivery address")
        self.address_input.setFixedHeight(78)
        self.address_input.setPlainText(self.customer.get("delivery_address", ""))
        check.addWidget(self.address_input)

        payment_label = QLabel("Payment Method")
        payment_label.setObjectName("sectionTitle")
        check.addWidget(payment_label)
        self.payment_combo = QComboBox()
        self.payment_combo.addItems(["Cash", "Card", "GCash"])
        check.addWidget(self.payment_combo)

        totals = QFrame()
        totals.setStyleSheet(
            f"background: #FFF8FA; border: 1px solid {BORDER}; border-radius: 13px;"
        )
        totals_layout = QVBoxLayout(totals)
        totals_layout.setContentsMargins(13, 11, 13, 11)
        self.subtotal_label = QLabel("Subtotal: ₱0.00")
        self.fees_label = QLabel("Bouquet fees: ₱0.00")
        self.down_label = QLabel("50% Down Payment: ₱0.00")
        self.balance_label = QLabel("Remaining Balance: ₱0.00")
        for label in (self.subtotal_label, self.fees_label, self.down_label, self.balance_label):
            label.setStyleSheet(f"color: {MUTED};")
            totals_layout.addWidget(label)
        total_caption = QLabel("TOTAL")
        total_caption.setStyleSheet(f"color: {DARK}; font-weight: 800;")
        self.total_label = QLabel("₱0.00")
        self.total_label.setObjectName("total")
        totals_layout.addWidget(total_caption)
        totals_layout.addWidget(self.total_label)
        check.addWidget(totals)

        place = QPushButton("Place My Order   →")
        place.setObjectName("primaryButton")
        place.setMinimumHeight(50)
        place.clicked.connect(self.place_order)
        check.addWidget(place)
        root.addWidget(checkout, 3)

        self.pages.addWidget(page)

    def set_category(self, category):
        self.active_category = category
        for key, button in self.category_buttons.items():
            button.setChecked(key == category)
        self.render_products()

    def render_products(self):
        while self.product_grid.count():
            item = self.product_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        search = self.search_input.text().strip().lower()
        visible = []
        for flower in self.all_flowers:
            category = category_for(flower["name"])
            if self.active_category != "All" and category != self.active_category:
                continue
            if search and search not in flower["name"].lower() and search not in flower["code"].lower():
                continue
            visible.append(flower)

        self.result_label.setText(f"Showing {len(visible)} lovely picks")
        if not visible:
            empty = QLabel("No flowers found. Try another search.  🌷")
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet(f"color: {MUTED}; padding: 35px;")
            self.product_grid.addWidget(empty, 0, 0)
            return

        for index, flower in enumerate(visible):
            card = self.create_product_card(flower)
            self.product_grid.addWidget(card, index // 3, index % 3)
        self.product_grid.setRowStretch((len(visible) + 2) // 3, 1)

    def create_product_card(self, flower):
        card = QFrame()
        card.setObjectName("productCard")
        card.setMinimumHeight(350)
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 11, 12, 12)
        layout.setSpacing(6)

        category = category_for(flower["name"])
        bg = {
            "Main Flowers": "#FFF0F4",
            "Fillers": "#F7F2FA",
            "Foliage": "#EEF5EC",
            "Wrappers": "#FFF3E9"
        }.get(category, PINK_LIGHT)

        art = QLabel()
        art.setObjectName("productEmoji")
        art.setAlignment(Qt.AlignCenter)
        art.setMinimumHeight(155)
        art.setMaximumHeight(165)
        art.setStyleSheet(f"background: {bg}; border-radius: 15px;")

        # Use the customer's existing product photos when available.
        image_files = {
            
        # MAIN FLOWERS
        "rose": "rose.png.jpg",
        "tulip": "tulips.png.jpg",
        "sunflower": "sunflower.png.jpg",
        "daisy": "daisy.png.jpg",
        "lily": "lily.png.jpg",
        "carnation": "carnation.jpg",

        # FILLERS
        "baby's breath": "babys_breath.jpg",
        "babys breath": "babys_breath.jpg",
        "statice": "statice.jpg",
        "aster": "aster.jpg",

        # FOLIAGE
        "eucalyptus": "eucalyptus.jpg",
        "leather leaf": "leather_leaf.jpg",
        "ruscus": "ruscus.jpg",

        # WRAPPERS
        "pink wrapper": "pink_wrapper.jpg",
        "kraft wrapper": "kraft_wrapper.jpg",
        "lavender wrapper": "lavender_wrapper.jpg",
        }

        image_name = image_files.get(flower["name"].lower())
        image_path = Path(__file__).with_name("images") / image_name if image_name else None
        if image_path and image_path.exists():
            pixmap = QPixmap(str(image_path))
            if not pixmap.isNull():
                art.setPixmap(
                    pixmap.scaled(
                        220, 150,
                        Qt.KeepAspectRatio,
                        Qt.SmoothTransformation
                    )
                )
        else:
            art.setText(flower_art(flower["name"]))
        layout.addWidget(art)

        name = QLabel(flower["name"])
        name.setStyleSheet(f"font-size: 12pt; font-weight: 800; color: {DARK};")
        layout.addWidget(name)

        detail = QLabel(f"{category}  •  Code {flower['code']}")
        detail.setStyleSheet(f"font-size: 9pt; color: {MUTED};")
        layout.addWidget(detail)

        stock = int(flower["quantity"])
        stock_text = "Out of stock" if stock <= 0 else f"{stock} pieces available"
        stock_label = QLabel(stock_text)
        stock_label.setStyleSheet(
            f"color: {'#B45F70' if stock <= 0 else GREEN_DARK}; font-size: 10pt;"
        )
        layout.addWidget(stock_label)

        bottom = QHBoxLayout()
        bottom.setSpacing(8)
        price = QLabel(f"₱{float(flower['price']):.2f}")
        price.setObjectName("price")
        bottom.addWidget(price)
        bottom.addStretch()

        quantity = QSpinBox()
        quantity.setRange(1, max(1, stock))
        quantity.setValue(1)
        quantity.setFixedWidth(68)
        quantity.setEnabled(stock > 0)
        quantity.setToolTip("Choose how many pieces to add")
        bottom.addWidget(quantity)

        add = QPushButton("＋ Add")
        add.setStyleSheet("font-size: 9pt; font-weight: 600;")
        add.setFixedWidth(82)
        add.setMinimumHeight(36)
        add.setEnabled(stock > 0)
        add.clicked.connect(
            lambda checked=False, code=flower["code"], spin=quantity:
                self.add_flower(code, spin.value())
        )
        bottom.addWidget(add)
        layout.addLayout(bottom)
        return card

    def add_flower(self, code, quantity=1):
        flower = get_flower_by_code(code)
        if not flower:
            QMessageBox.warning(self, "Unavailable", "This product could not be found. Refresh the inventory.")
            self.refresh_inventory()
            return
        try:
            add_to_cart(self.cart, flower, quantity)
            self.refresh_cart()
        except ValueError as error:
            QMessageBox.warning(self, "Cannot Add Product", str(error))

    def refresh_cart(self):
        self.cart_table.setRowCount(len(self.cart))
        total_items = 0
        for row, item in enumerate(self.cart.values()):
            total_items += int(item["quantity"])
            values = [
                item["name"],
                str(item["quantity"]),
                f"₱{item['price'] * item['quantity']:.2f}"
            ]
            for col, value in enumerate(values):
                self.cart_table.setItem(row, col, QTableWidgetItem(value))
        self.cart_count_label.setText(f"{total_items} item(s)")
        self.update_total()

    def remove_cart_item(self):
        row = self.cart_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Select an Item", "Select a flower from your order first.")
            return
        code = list(self.cart.keys())[row]
        self.cart.pop(code, None)
        self.refresh_cart()

    def clear_cart(self):
        if not self.cart:
            return
        answer = QMessageBox.question(
            self, "Clear Order", "Remove all flowers from your current order?",
            QMessageBox.Yes | QMessageBox.No
        )
        if answer == QMessageBox.Yes:
            self.cart.clear()
            self.bouquet_check.setChecked(False)
            self.refresh_cart()

    def update_total(self):
        subtotal, labor, wrapper, total = calculate_total(
            self.cart, self.bouquet_check.isChecked()
        )
        down = round(total * 0.50, 2)
        balance = round(total - down, 2)
        self.subtotal_label.setText(f"Subtotal: ₱{subtotal:.2f}")
        self.fees_label.setText(f"Bouquet fees: ₱{labor + wrapper:.2f}")
        self.total_label.setText(f"₱{total:.2f}")
        self.down_label.setText(f"50% Down Payment: ₱{down:.2f}")
        self.balance_label.setText(f"Remaining Balance: ₱{balance:.2f}")

    def place_order(self):
        if not self.cart:
            QMessageBox.warning(self, "Empty Order", "Add at least one flower before checkout.")
            return
        address = self.address_input.toPlainText().strip()
        if not address:
            QMessageBox.warning(self, "Missing Address", "Please enter your delivery address.")
            return

        items = [{"code": item["code"], "quantity": item["quantity"]} for item in self.cart.values()]
        answer = QMessageBox.question(
            self, "Confirm Order", "Are you sure you want to place this order?",
            QMessageBox.Yes | QMessageBox.No
        )
        if answer != QMessageBox.Yes:
            return

        success, message, receipt = create_order(
            self.customer["customer_id"], items, address,
            self.bouquet_check.isChecked(), self.payment_combo.currentText()
        )
        if not success:
            QMessageBox.warning(self, "Order Not Placed", message)
            self.refresh_inventory()
            return

        dialog = QDialog(self)
        dialog.setWindowTitle(f"Bloomscape Receipt | Order #{receipt['order_id']}")
        dialog.resize(540, 620)
        dialog.setStyleSheet(APP_STYLE)
        box = QVBoxLayout(dialog)
        heading = QLabel("Thank You For Your Order! ♡")
        heading.setObjectName("pageTitle")
        heading.setAlignment(Qt.AlignCenter)
        box.addWidget(heading)
        receipt_text = QTextEdit()
        receipt_text.setReadOnly(True)
        receipt_text.setPlainText(generate_receipt(receipt, self.customer))
        receipt_text.setStyleSheet(
            f"font-family: Consolas; font-size: 10pt; background: #FFFCFD; color: {INK};"
        )
        box.addWidget(receipt_text)
        done = QPushButton("Done")
        done.setObjectName("primaryButton")
        done.clicked.connect(dialog.accept)
        box.addWidget(done)
        dialog.exec_()

        self.cart.clear()
        self.bouquet_check.setChecked(False)
        self.refresh_cart()
        self.refresh_inventory()
        self.refresh_orders()
        self.show_page(2)

    # ---------------- INVENTORY PAGE ----------------
    def build_inventory_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(12)

        title = QLabel("Inventory & Stock")
        title.setObjectName("pageTitle")
        subtitle = QLabel("A clear view of the flowers and supplies available in the shop.")
        subtitle.setObjectName("muted")
        layout.addWidget(title)
        layout.addWidget(subtitle)

        card, card_layout = make_card("AVAILABLE PRODUCTS")
        self.inventory_table = make_table(["Code", "Product Name", "Category", "Available Stock", "Price"])
        self.inventory_table.setMinimumHeight(350)
        card_layout.addWidget(self.inventory_table)

        buttons = QHBoxLayout()
        refresh = QPushButton("↻  Refresh Stock")
        refresh.setObjectName("secondary")
        refresh.clicked.connect(self.refresh_inventory)
        buttons.addWidget(refresh)
        buttons.addStretch()
        card_layout.addLayout(buttons)
        layout.addWidget(card)
        layout.addStretch()
        self.pages.addWidget(page)

    def refresh_inventory(self):
        self.all_flowers = get_all_flowers()
        if hasattr(self, "inventory_table"):
            self.inventory_table.setRowCount(len(self.all_flowers))
            for row, flower in enumerate(self.all_flowers):
                values = [
                    flower["code"], flower["name"], category_for(flower["name"]),
                    str(flower["quantity"]), f"₱{float(flower['price']):.2f}"
                ]
                for col, value in enumerate(values):
                    item = QTableWidgetItem(value)
                    if col == 3:
                        stock = int(flower["quantity"])
                        if stock <= 3:
                            item.setForeground(Qt.darkRed)
                        elif stock <= 5:
                            item.setForeground(Qt.darkYellow)
                    self.inventory_table.setItem(row, col, item)
        if hasattr(self, "product_grid"):
            self.render_products()
        if hasattr(self, "cart_table"):
            self.update_total()

    # ---------------- ORDER HISTORY PAGE ----------------
    def build_orders_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(12)

        title = QLabel("Your Orders")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Keep track of your purchases and manage pending orders.")
        subtitle.setObjectName("muted")
        layout.addWidget(title)
        layout.addWidget(subtitle)

        card, card_layout = make_card("ORDER HISTORY")
        self.orders_table = make_table([
            "Order #", "Date", "Total", "Down Payment", "Balance",
            "Payment", "Payment Status", "Order Status"
        ])
        self.orders_table.setMinimumHeight(350)
        card_layout.addWidget(self.orders_table)

        buttons = QHBoxLayout()
        refresh = QPushButton("↻  Refresh Orders")
        refresh.setObjectName("secondary")
        refresh.clicked.connect(self.refresh_orders)
        cancel = QPushButton("Cancel Selected Order")
        cancel.clicked.connect(self.cancel_selected_order)
        buttons.addWidget(refresh)
        buttons.addStretch()
        buttons.addWidget(cancel)
        card_layout.addLayout(buttons)
        layout.addWidget(card)
        layout.addStretch()
        self.pages.addWidget(page)

    def refresh_orders(self):
        if not hasattr(self, "orders_table"):
            return
        orders = get_customer_orders(self.customer["customer_id"])
        self.orders_table.setRowCount(len(orders))
        for row, order in enumerate(orders):
            values = [
                str(order["order_id"]), str(order["order_date"]),
                f"₱{float(order['total_amount']):.2f}",
                f"₱{float(order['down_payment']):.2f}",
                f"₱{float(order['remaining_balance']):.2f}",
                order["payment_method"], order["payment_status"], order["order_status"]
            ]
            for col, value in enumerate(values):
                item = QTableWidgetItem(value)
                if col == 7:
                    if value == "Cancelled":
                        item.setForeground(Qt.darkRed)
                    elif value == "Pending":
                        item.setForeground(Qt.darkGreen)
                self.orders_table.setItem(row, col, item)

    def cancel_selected_order(self):
        row = self.orders_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Select an Order", "Please select an order to cancel.")
            return
        order_id = int(self.orders_table.item(row, 0).text())
        answer = QMessageBox.question(
            self, "Confirm Cancellation",
            f"Are you sure you want to cancel order #{order_id}?\nThe flower stock will be restored.",
            QMessageBox.Yes | QMessageBox.No
        )
        if answer != QMessageBox.Yes:
            return
        success, message = cancel_order(order_id, self.customer["customer_id"])
        if success:
            QMessageBox.information(self, "Order Cancelled", message)
        else:
            QMessageBox.warning(self, "Cannot Cancel Order", message)
        self.refresh_orders()
        self.refresh_inventory()

    def show_page(self, index):
        self.pages.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

    def logout(self):
        answer = QMessageBox.question(
            self, "Log Out", "Are you sure you want to log out?",
            QMessageBox.Yes | QMessageBox.No
        )
        if answer == QMessageBox.Yes:
            self.close()


# ============================================================
# RUN APPLICATION
# ============================================================
def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(APP_STYLE)

    if not test_connection():
        QMessageBox.critical(
            None, "Database Error",
            "Could not open the Bloomscape SQLite database."
        )
        return

    login_dialog = LoginDialog()
    if login_dialog.exec_() == QDialog.Accepted and login_dialog.customer:
        window = MainWindow(login_dialog.customer)
        window.show()
        sys.exit(app.exec_())


if __name__ == "__main__":
    main()
