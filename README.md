#### MUST USE LINUX or wsl
#### If not running Ubuntu 22.04 install Docker:
```
sudo apt update && sudo apt install ca-certificates curl gnupg
sudo install -m 0755 -d /etc/apt/keyrings && curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg && sudo chmod a+r /etc/apt/keyrings/docker.gpg && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update && sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```
If you are wanting graphical interfaces (reccommended) 
```
docker run -it \
  --net=host \
  --ipc=host \
  --env="DISPLAY=$DISPLAY" \
  --env="WAYLAND_DISPLAY=$WAYLAND_DISPLAY" \
  --env="XDG_RUNTIME_DIR=$XDG_RUNTIME_DIR" \
  --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
  --volume="$XDG_RUNTIME_DIR:$XDG_RUNTIME_DIR:rw" \
    osrf/ros:humble-desktop
```
```
apt-get update
apt-get install -y ros-humble-ros-ign-gazebo ros-humble-ros-ign-bridge ros-humble-ros-ign-image-interface
```
```
cd home
git clone https://github.com/RobotMabbs/URC/
```
#### Update neccessary packages and what not
```
apt-get update
rosdep init
rosdep update
rosdep install --from-paths src --ignore-src -r -y
```
```
cd ros2_ws/src
colcon build --symlink-install
source install/setup.bash
ros2 launch Rover gazebo.launch.py gz_args:="-r empty.sdf"
```
