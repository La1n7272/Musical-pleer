from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform,QShortcut)
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QSlider,
    QVBoxLayout, QWidget, QFileDialog, QAbstractItemView, QMessageBox)
#import res-rc_rc
from PySide6.QtMultimedia import QMediaPlayer,QAudioOutput
from designer import Ui_MainWindow
import sys
import os
import json
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)



        self.zv = 0
        self.ui.label_col_zv.setText(f"Звуков:{self.zv}")

        self.pleer = QMediaPlayer()
        self.audio = QAudioOutput()
        self.pleer.setAudioOutput(self.audio)


        self.ui.horizontalSlider_zvuk.setRange(0,100)
        self.ui.horizontalSlider_zvuk.setValue(50)
        self.ui.horizontalSlider_zvuk.valueChanged.connect(self.zvuk)

        self.ui.listWidget.setSelectionMode(QAbstractItemView.MultiSelection)
        self.ctr_a = QShortcut(QKeySequence("Ctrl+A"),self)
        self.ctr_a.activated.connect(self.v_v)

        self.ui.action_5.triggered.connect(self.v_v)


        self.ui.lineEdit.textChanged.connect(self.nayti)

        self.ui.action_fail.triggered.connect(self.fail)

        self.ui.pushButton_play.clicked.connect(self.zapusk)
        self.pl = False

        self.ui.pushButton_right.clicked.connect(self.right)
        self.ui.pushButton_left.clicked.connect(self.left)

        self.pleer.positionChanged.connect(self.slider)
        self.pleer.positionChanged.connect(self.time)
        self.pleer.durationChanged.connect(self.set_slider)


        self.Del = QShortcut(QKeySequence("Del"),self)
        self.Del.activated.connect(self.delet)

        self.ui.action_pravka.triggered.connect(self.delet)


        self.ui.action_vos.triggered.connect(self.vos)


        self.ui.action_10.triggered.connect(self.pause)


        self.ui.action_3.triggered.connect(self.stop)


        self.ctr_f = QShortcut(QKeySequence("Ctrl+F"),self)
        self.ctr_f.activated.connect(self.poisk)

        self.ui.action_3.triggered.connect(self.poisk)


        self.ui.action_spravka.triggered.connect(self.mess_box)




    def mess_box(self):
        self.okno = QMessageBox()
        self.okno.setWindowTitle("О программе")
        self.okno.setText("Короче разраб La1n,всё")
        self.okno.setStandardButtons(QMessageBox.Ok)
        self.okno.buttonClicked.connect(self.p)

        self.okno.exec()
    def p(self):
        self.close()
    def v_v(self):
        for i in range(self.ui.listWidget.count()):
            self.item = self.ui.listWidget.item(i)
            self.item.setSelected(True)



    def poisk(self):
        self.ui.lineEdit.setFocus()

    def stop(self):
        self.close()
    def pause(self):
        self.cur_item = self.ui.listWidget.currentItem()
        if self.cur_item:
            if self.pl == True:
                if self.pleer.playbackState() != QMediaPlayer.PausedState:
                    self.pleer.pause()
                    self.pl = False

    def vos(self):
        self.cur_item = self.ui.listWidget.currentItem()
        if self.cur_item:
            if self.pl == False:
                if self.pleer.playbackState() == QMediaPlayer.PausedState:
                    self.pleer.play()
                    self.pl = True
                else:
                    self.r = self.cur_item.data(Qt.UserRole)
                    self.pleer.setSource(QUrl.fromLocalFile(self.r))
                    self.pleer.play()
                    self.pl = True


        self.x = self.cur_item.text()
        self.ui.label_notrek.setText(self.x)

    def delet(self):
        self.cur_item = self.ui.listWidget.currentItem()
        if self.cur_item:
            self.ui.listWidget.takeItem(self.ui.listWidget.row(self.cur_item))
            self.zv -= 1
            self.ui.label_col_zv.setText(f"Звуков:{self.zv}")

    def time(self,pos):
        self.pos_s = pos // 1000
        self.dur_s = self.pleer.duration() // 1000

        self.pos_m = self.pos_s // 60
        self.pos_s = self.pos_s % 60

        self.dur_m = self.dur_s // 60
        self.dur_s = self.dur_s % 60

        self.ui.label_time.setText(f"{self.pos_m}:{self.pos_s} / {self.dur_m}:{self.dur_s}")
    def zvuk(self,r):
        self.audio.setVolume(r/100)

    def set_slider(self,duration):
        self.ui.horizontalSlider_time_trek.setRange(0,duration)
    def slider(self,position):
        self.ui.horizontalSlider_time_trek.setValue(position)

    def right(self):
        self.index = self.ui.listWidget.currentRow()
        if self.index < self.ui.listWidget.count() -1:
            self.ui.listWidget.setCurrentRow(self.index + 1)
            self.pl = False
            self.zapusk()
    def left(self):
        self.index = self.ui.listWidget.currentRow()
        if self.index > 0:
            self.ui.listWidget.setCurrentRow(self.index - 1)
            self.pl = False
            self.zapusk()



    def zapusk(self):
        self.cur_item = self.ui.listWidget.currentItem()
        if self.cur_item:
            if self.pl == False:
                if self.pleer.playbackState() == QMediaPlayer.PausedState:
                    self.pleer.play()
                    self.pl = True
                else:
                    self.r = self.cur_item.data(Qt.UserRole)
                    self.pleer.setSource(QUrl.fromLocalFile(self.r))
                    self.pleer.play()
                    self.pl = True

            else:
                self.pleer.pause()
                self.pl = False
        self.x = self.cur_item.text()          #Может если не выбрать трек баговаться
        self.ui.label_notrek.setText(self.x)

    def nayti(self):
        self.text = self.ui.lineEdit.text()
        self.count = self.ui.listWidget.count()
        for i in range(self.count):
            self.item = self.ui.listWidget.item(i)
            if self.text.lower() in self.item.text().lower():
                self.item.setHidden(False)
            else:
                self.item.setHidden(True)

    #@QtCore.pyqtSlot()
    def fail(self):
        self.fname = QFileDialog.getOpenFileName(self,"Выберите музыку")[0]


        if self.fname:
            self.it = QListWidgetItem(os.path.basename(self.fname))
            self.it.setData(Qt.UserRole, self.fname)

            self.ui.listWidget.addItem(self.it)
            self.zv += 1
            self.ui.label_col_zv.setText(f"Звуков:{self.zv}")






if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    sys.exit(app.exec())