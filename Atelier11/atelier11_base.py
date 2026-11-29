import math

from maya import cmds
from maya import OpenMayaUI as omui
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QSlider,
    QLabel,
    QPushButton,
)
from shiboken6 import wrapInstance


def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)


class RockMaker(QDialog):
    def __init__(self):
        super().__init__(maya_main_window())
        self.setWindowTitle("Rock Maker")
        self.setMinimumWidth(260)
        self.build_ui()

    def build_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()
        layout.addLayout(form)

        self.subdivisions_slider = self.add_slider(form, "Subdivisions", 4, 64, 20)
        self.amplitude_slider = self.add_slider(form, "Amplitude", 0, 100, 30, divisor=100)
        self.frequency_slider = self.add_slider(form, "Frequency", 5, 80, 30, divisor=10)
        self.seed_slider = self.add_slider(form, "Seed", 0, 100, 0)

        create_button = QPushButton("Create rock")
        create_button.clicked.connect(self.make_rock)
        layout.addWidget(create_button)

    def add_slider(self, form, name, minimum, maximum, value, divisor=1):
        slider = QSlider(Qt.Horizontal)
        slider.setRange(minimum, maximum)
        slider.setValue(value)

        value_label = QLabel(f"{value / divisor:g}")
        value_label.setMinimumWidth(30)
        slider.valueChanged.connect(lambda v: value_label.setText(f"{v / divisor:g}"))

        row = QHBoxLayout()
        row.addWidget(slider)
        row.addWidget(value_label)
        form.addRow(name, row)
        return slider

    def make_rock(self):
        self.create_rock(
            self.subdivisions_slider.value(),
            self.amplitude_slider.value() / 100,
            self.frequency_slider.value() / 10,
            self.seed_slider.value(),
        )

    def create_rock(self, subdivisions, amplitude, frequency, seed):
        # étape 1 : créer une sphère

        sphere = cmds.polySphere(radius = 3, subdivisionsAxis=subdivisions, subdivisionsHeight=subdivisions, name="sphere_vertex" )[0]#Quand je cree la sphere
        #Va se nommer sphere_vertex sur maya
        vertices= cmds.ls(f"{sphere}.vtx[*]", flatten=True)#.vtx cible les vertices dans maya (points) et [*] prends tout les points
        #Flatten = aplatir -->list pour les points/vertices
 
        # étape 2 : faire une for loop sur chacun des vertices
        for vertex in vertices:
            print (vertex)
            x, y, z = cmds.pointPosition(vertex, local=True)#coordonner, espace local
            
        # étape 3 : déplacer chaque vertex avec un valeur aléatoire (get_bump) * amplitude
            offset = self.get_bump(x, y, z, frequency, seed) * amplitude # deformation
            cmds.move(offset, offset, offset, vertex, relative=True)# (x, y, z --> offset), position actuelle

        pass

    def get_bump(self, x, y, z, frequency, seed): #ajouter le self pour fontionner create_rock
        return (math.sin(x * frequency + seed)
                + math.sin(y * frequency + seed * 2)
                + math.sin(z * frequency + seed * 3)) / 3


def show_tool():
    global tool_window
    try:
        tool_window.close()
    except Exception:
        pass
    tool_window = RockMaker()
    tool_window.show()


show_tool()
