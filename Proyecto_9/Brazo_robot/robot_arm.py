import pybullet as p
import pybullet_data
import time
import math

# Conectar a PyBullet con interfaz gráfica
p.connect(p.GUI)

# Configurar entorno
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.resetSimulation()
p.setGravity(0, 0, -9.8)
p.loadURDF("plane.urdf")

# Cargar el brazo
robot = p.loadURDF("urdf/simple_arm.urdf", [0, 0, 0], useFixedBase=True)

# Obtener número de articulaciones
num_joints = p.getNumJoints(robot)
print(f"Número de articulaciones: {num_joints}")

# Movimiento simple de los motores
t = 0
while True:
    target1 = 0.5 * math.sin(t)
    target2 = 0.5 * math.cos(t)

    p.setJointMotorControl2(robot, 0, p.POSITION_CONTROL, targetPosition=target1)
    p.setJointMotorControl2(robot, 1, p.POSITION_CONTROL, targetPosition=target2)

    p.stepSimulation()
    t += 0.05
    time.sleep(1. / 240.)
