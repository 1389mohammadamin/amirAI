
STYLESHEET = """
* {
    font-family: "Segoe UI", "Tahoma";
}

QMainWindow, QWidget#Central {
    background-color: #080711;
    color: #F0EAFE;
}

QFrame#Sidebar {
    background-color: rgba(19, 13, 33, 245);
    border-right: 1px solid #382653;
}

QFrame#Header {
    background-color: rgba(17, 12, 29, 220);
    border-bottom: 1px solid #382653;
}

QFrame#Panel {
    background-color: rgba(27, 19, 43, 225);
    border: 1px solid #493365;
    border-radius: 16px;
}

QFrame#ChatArea {
    background-color: rgba(18, 13, 30, 235);
    border: 1px solid #493365;
    border-radius: 18px;
}

QLabel {
    color: #EDE5FC;
    background: transparent;
}

QLabel#Logo {
    font-size: 24px;
    font-weight: 900;
    color: #C29AFF;
    letter-spacing: 3px;
}

QLabel#Subtitle {
    color: #87749F;
    font-size: 10px;
    letter-spacing: 1px;
}

QLabel#SectionTitle {
    font-size: 21px;
    font-weight: 700;
    color: #E9DDFB;
}

QLabel#Muted {
    color: #9382A9;
    font-size: 12px;
}

QLabel#Status {
    color: #55DDB0;
    background-color: #102A26;
    border: 1px solid #28614F;
    border-radius: 9px;
    padding: 7px 12px;
    font-size: 11px;
    font-weight: bold;
}

QPushButton {
    background-color: #211735;
    color: #D4C3EE;
    border: 1px solid #493366;
    border-radius: 10px;
    padding: 11px 14px;
}

QPushButton:hover {
    background-color: #35224E;
    border: 1px solid #A779E8;
    color: white;
}

QPushButton:pressed {
    background-color: #171024;
}

QPushButton#NavButton {
    background-color: transparent;
    border: 1px solid transparent;
    color: #A293B9;
    text-align: left;
    padding: 13px 12px;
    font-size: 13px;
}

QPushButton#NavButton:hover {
    background-color: #291D3D;
    border: 1px solid #65458B;
    color: #C6A0FF;
}

QPushButton#PrimaryButton {
    background-color: #7542B5;
    color: white;
    border: 1px solid #A878F0;
    font-weight: bold;
    padding: 12px 20px;
}

QPushButton#PrimaryButton:hover {
    background-color: #925BDB;
}

QLineEdit {
    background-color: rgba(25, 17, 40, 230);
    color: #F0EAFE;
    border: 1px solid #523B72;
    border-radius: 13px;
    padding: 15px;
    font-size: 13px;
}

QLineEdit:focus {
    border: 1px solid #B18AFF;
    background-color: #211733;
}

QScrollArea {
    background-color: transparent;
    border: none;
}

QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

QScrollBar:vertical {
    background: transparent;
    width: 7px;
}

QScrollBar::handle:vertical {
    background: #62458C;
    border-radius: 4px;
    min-height: 30px;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QToolTip {
    background-color: #211735;
    color: white;
    border: 1px solid #A779E8;
    padding: 6px;
}
"""
