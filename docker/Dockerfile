# ===========================
# Dockerfile for PointMamba
# ===========================

# Base image
FROM nvcr.io/nvidia/pytorch:22.08-py3

RUN conda create -n pointmamba python=3.9
RUN conda init bash
RUN source ~/.bashrc
WORKDIR /PointMamba
RUN cd PointMamba && pip install -r requirements.txt
RUN export LD_LIBRARY_PATH=/usr/local/cuda/lib64:/usr/local/cuda/targets/x86_64-linux/lib:/opt/conda/envs/pointmamba/lib
RUN cd ./extensions/chamfer_dist && python setup.py install
RUN cd /PointMamba/extensions/emd && python setup.py install
RUN pip install "git+https://github.com/erikwijmans/Pointnet2_PyTorch.git#egg=pointnet2_ops&subdirectory=pointnet2_ops_lib"
RUN pip install --upgrade https://github.com/unlimblue/KNN_CUDA/releases/download/0.2/KNN_CUDA-0.2-py3-none-any.whl
RUN cd /PointMamba
RUN pip install causal_conv1d-1.2.1.tar.gz
RUN cd /PointMamba/mamba && pip install .
RUN pip install transformers==4.37.1
RUN apt-get update && apt-get install -y libgl1 libglib2.0-0
# Tại /PointMamba (container)
RUN pip install "numpy<2" --upgrade
RUN pip install opencv-python==4.9.0.80
RUN cd /PointMamba/
RUN CUDA_VISIBLE_DEVICES=0 python main.py --config cfgs/pretrain.yaml --exp_name nlg_model