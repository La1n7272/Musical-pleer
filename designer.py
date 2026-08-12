# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'musical_pleer.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QSlider,
    QWidget)
#import res-rc_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(870, 545)
        MainWindow.setStyleSheet(u"")
        self.action_fail = QAction(MainWindow)
        self.action_fail.setObjectName(u"action_fail")
        self.action_3 = QAction(MainWindow)
        self.action_3.setObjectName(u"action_3")
        self.action_pravka = QAction(MainWindow)
        self.action_pravka.setObjectName(u"action_pravka")
        self.action_5 = QAction(MainWindow)
        self.action_5.setObjectName(u"action_5")
        self.action_7 = QAction(MainWindow)
        self.action_7.setObjectName(u"action_7")
        self.action_vos = QAction(MainWindow)
        self.action_vos.setObjectName(u"action_vos")
        self.action_10 = QAction(MainWindow)
        self.action_10.setObjectName(u"action_10")
        self.action_spravka = QAction(MainWindow)
        self.action_spravka.setObjectName(u"action_spravka")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(0, 450, 871, 81))
        self.frame.setStyleSheet(u"QFrame{\n"
"      background: #f0f0f0\n"
"     \n"
"}")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.pushButton_left = QPushButton(self.frame)
        self.pushButton_left.setObjectName(u"pushButton_left")
        self.pushButton_left.setGeometry(QRect(42, 20, 51, 41))
        self.pushButton_left.setStyleSheet(u"QPushButton{\n"
"border-radius:15px;\n"
"background-color: rgb(255, 255, 255);\n"
"padding:0px;\n"
"color: rgb(255, 255, 255);\n"
"}\n"
"QPushButton:pressed{\n"
" padding-top: 2px;     \n"
" padding-left: 2px; \n"
"\n"
"}\n"
"QPushButton:hover{\n"
"background-color: #bdbdbd;\n"
"}")
        icon = QIcon()
        icon.addFile(u"C:/Users/User/Videos/Python/PycharmProjects/icons/first_page_24dp_000000_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_left.setIcon(icon)
        self.pushButton_right = QPushButton(self.frame)
        self.pushButton_right.setObjectName(u"pushButton_right")
        self.pushButton_right.setGeometry(QRect(168, 20, 51, 41))
        self.pushButton_right.setStyleSheet(u"QPushButton{\n"
"border-radius:15px;\n"
"background-color: rgb(255, 255, 255);\n"
"padding:0px;\n"
"color: rgb(255, 255, 255);\n"
"}\n"
"QPushButton:pressed{\n"
" padding-top: 2px;     \n"
" padding-left: 2px; \n"
"\n"
"}\n"
"QPushButton:hover{\n"
"background-color: #bdbdbd;\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u"C:/Users/User/Videos/Python/PycharmProjects/icons/last_page_24dp_000000_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_right.setIcon(icon1)
        self.label_notrek = QLabel(self.frame)
        self.label_notrek.setObjectName(u"label_notrek")
        self.label_notrek.setGeometry(QRect(330, 10, 71, 16))
        self.horizontalSlider_time_trek = QSlider(self.frame)
        self.horizontalSlider_time_trek.setObjectName(u"horizontalSlider_time_trek")
        self.horizontalSlider_time_trek.setGeometry(QRect(270, 40, 341, 20))
        self.horizontalSlider_time_trek.setStyleSheet(u"QSlider::groove:horizontal {\n"
"\n"
"    height: 6px;\n"
"\n"
"    background: #9070FF;\n"
"\n"
"    border-radius: 3px;\n"
"\n"
"}\n"
"\n"
"QSlider::sub-page:horizontal {\n"
"\n"
"    background: #6851b9;\n"
"\n"
"    border-radius: 3px;\n"
"\n"
"}\n"
"\n"
"QSlider::handle:horizontal {\n"
"\n"
"    background: #9070FF;\n"
"\n"
"    border: 1px solid #888;\n"
"\n"
"    width: 16px;\n"
"\n"
"    margin: -5px 0;\n"
"\n"
"    border-radius: 8px;\n"
"\n"
"}")
        self.horizontalSlider_time_trek.setOrientation(Qt.Orientation.Horizontal)
        self.horizontalSlider_zvuk = QSlider(self.frame)
        self.horizontalSlider_zvuk.setObjectName(u"horizontalSlider_zvuk")
        self.horizontalSlider_zvuk.setGeometry(QRect(680, 20, 151, 20))
        self.horizontalSlider_zvuk.setStyleSheet(u"QSlider::groove:horizontal {\n"
"\n"
"    height: 6px;\n"
"\n"
"    background: white;\n"
"\n"
"    border-radius: 3px;\n"
"\n"
"}\n"
"\n"
"QSlider::sub-page:horizontal {\n"
"\n"
"    background: #6851b9;\n"
"\n"
"    border-radius: 3px;\n"
"\n"
"}\n"
"\n"
"QSlider::handle:horizontal {\n"
"\n"
"    background: #9070FF;\n"
"\n"
"    border: 1px solid #888;\n"
"\n"
"    width: 16px;\n"
"\n"
"    margin: -5px 0;\n"
"\n"
"    border-radius: 8px;\n"
"\n"
"}")
        self.horizontalSlider_zvuk.setOrientation(Qt.Orientation.Horizontal)
        self.label_icon_zv = QLabel(self.frame)
        self.label_icon_zv.setObjectName(u"label_icon_zv")
        self.label_icon_zv.setGeometry(QRect(640, 20, 21, 21))
        self.label_icon_zv.setPixmap(QPixmap(u"C:/Users/User/Videos/Python/PycharmProjects/icons/icons8-\u0437\u0432\u0443\u043a-50.png"))
        self.label_icon_zv.setScaledContents(True)
        self.pushButton_play = QPushButton(self.frame)
        self.pushButton_play.setObjectName(u"pushButton_play")
        self.pushButton_play.setGeometry(QRect(102, 17, 51, 51))
        self.pushButton_play.setStyleSheet(u"QPushButton{\n"
"	background-color: rgb(104, 81, 185);\n"
"border-radius:20px;\n"
"background-color: #9070FF;\n"
"padding:0px;\n"
"color: rgb(255, 255, 255);\n"
"}\n"
"QPushButton:pressed{\n"
" padding-top: 2px;     \n"
" padding-left: 2px; \n"
"background-color: #6851b9\n"
"}\n"
"QPushButton:hover{\n"
"background-color: #7A58FF;\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u"C:/Users/User/Videos/Python/PycharmProjects/icons/free-icon-play-727245.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_play.setIcon(icon2)
        self.pushButton_play.setCheckable(False)
        self.pushButton_play.setChecked(False)
        self.frame_icon_music = QFrame(self.frame)
        self.frame_icon_music.setObjectName(u"frame_icon_music")
        self.frame_icon_music.setGeometry(QRect(280, 10, 41, 31))
        font = QFont()
        font.setPointSize(10)
        self.frame_icon_music.setFont(font)
        self.frame_icon_music.setStyleSheet(u"background-color: rgb(237, 181, 255);\n"
"border-radius:7px;")
        self.frame_icon_music.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_icon_music.setFrameShadow(QFrame.Shadow.Raised)
        self.label_icon_music = QLabel(self.frame_icon_music)
        self.label_icon_music.setObjectName(u"label_icon_music")
        self.label_icon_music.setGeometry(QRect(10, 6, 21, 21))
        self.label_icon_music.setPixmap(QPixmap(u"C:/Users/User/Videos/Python/PycharmProjects/icons/free-icon-music-5577489.png"))
        self.label_icon_music.setScaledContents(True)
        self.label_time = QLabel(self.frame)
        self.label_time.setObjectName(u"label_time")
        self.label_time.setGeometry(QRect(330, 27, 101, 16))
        self.label_col_zv = QLabel(self.frame)
        self.label_col_zv.setObjectName(u"label_col_zv")
        self.label_col_zv.setGeometry(QRect(420, 10, 61, 16))
        self.listWidget = QListWidget(self.centralwidget)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setGeometry(QRect(20, 60, 831, 391))
        self.listWidget.setStyleSheet(u"border: none;\n"
"border-radius:20px;\n"
"background-color: white;\n"
"\n"
"")
        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(30, 20, 821, 31))
        self.lineEdit.setStyleSheet(u"border-radius:7px;")
        self.lineEdit.setFrame(True)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 870, 22))
        self.menu = QMenu(self.menubar)
        self.menu.setObjectName(u"menu")
        self.menu_2 = QMenu(self.menubar)
        self.menu_2.setObjectName(u"menu_2")
        self.menu_3 = QMenu(self.menubar)
        self.menu_3.setObjectName(u"menu_3")
        self.menu_4 = QMenu(self.menubar)
        self.menu_4.setObjectName(u"menu_4")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menu.menuAction())
        self.menubar.addAction(self.menu_2.menuAction())
        self.menubar.addAction(self.menu_3.menuAction())
        self.menubar.addAction(self.menu_4.menuAction())
        self.menu.addAction(self.action_fail)
        self.menu.addSeparator()
        self.menu.addAction(self.action_3)
        self.menu_2.addAction(self.action_pravka)
        self.menu_2.addSeparator()
        self.menu_2.addAction(self.action_5)
        self.menu_2.addSeparator()
        self.menu_2.addAction(self.action_7)
        self.menu_3.addAction(self.action_vos)
        self.menu_3.addSeparator()
        self.menu_3.addAction(self.action_10)
        self.menu_4.addAction(self.action_spravka)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.action_fail.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0437\u0432\u0443\u043a\u043e\u0432\u044b\u0435 \u0444\u0430\u0439\u043b\u044b", None))
        self.action_3.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0445\u043e\u0434                                    Alt+F4", None))
        self.action_pravka.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u044b\u0439 \u043f\u0443\u043d\u043a\u0442    Del", None))
        self.action_5.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u0432\u0441\u0451                            Ctrl+A", None))
        self.action_7.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0438\u0441\u043a                                      Ctrl+F", None))
        self.action_vos.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u044b\u0439 \u0444\u0430\u0439\u043b", None))
        self.action_10.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u0438\u043e\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c(\u0432\u043e\u0437\u043e\u0431\u043d\u043e\u0432\u0438\u0442\u044c)", None))
        self.action_spravka.setText(QCoreApplication.translate("MainWindow", u"\u041e \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0435", None))
        self.pushButton_left.setText("")
        self.pushButton_right.setText("")
        self.label_notrek.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0435\u0442 \u0442\u0440\u0435\u043a\u0430", None))
        self.label_icon_zv.setText("")
        self.pushButton_play.setText("")
        self.label_icon_music.setText("")
        self.label_time.setText(QCoreApplication.translate("MainWindow", u"00:00 / 00:00", None))
        self.label_col_zv.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0432\u0443\u043a\u043e\u0432: 0", None))
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0438\u0441\u043a...", None))
        self.menu.setTitle(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u0439\u043b", None))
        self.menu_2.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u0430\u0432\u043a\u0430", None))
        self.menu_3.setTitle(QCoreApplication.translate("MainWindow", u"\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0434\u0435\u043d\u0438\u0435", None))
        self.menu_4.setTitle(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430", None))
    # retranslateUi