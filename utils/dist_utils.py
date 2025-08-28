import os

import torch
import torch.multiprocessing as mp
from torch import distributed as dist



def init_dist(launcher, backend='nccl', **kwargs):
    """
    Initialize distributed backend with launcher
    Khởi tạo môi trường huấn luyện phân tán tùy theo kiểu launcher (ở đây hỗ trợ 'pytorch').

    Args:
        launcher (str): The launcher type. Currently support 'pytorch'.
        backend (str): The backend type. Default is 'nccl'.
        **kwargs: Additional keyword arguments to pass to the launcher.
    """
    if mp.get_start_method(allow_none=True) is None:
        # Set the start method to 'spawn' if it's not set
        mp.set_start_method('spawn')
    if launcher == 'pytorch':
        _init_dist_pytorch(backend, **kwargs)
    else:
        raise ValueError(f'Invalid launcher type: {launcher}')


def _init_dist_pytorch(backend, **kwargs):
    """Initialize distributed backend with PyTorch

    This function initializes the distributed backend with PyTorch.

    Args:
        backend (str): The backend type. Default is 'nccl'.
        **kwargs: Additional keyword arguments to pass to the dist.init_process_group() function.
    """
    # Get the rank from the RANK environment variable, which is set by the launcher
    rank = int(os.environ['RANK'])
    # Get the number of GPUs available
    num_gpus = torch.cuda.device_count()
    # Set the device to the current rank's GPU
    torch.cuda.set_device(rank % num_gpus)
    # Initialize the distributed process group
    dist.init_process_group(backend=backend, **kwargs)
    # Print a message indicating that the distributed backend has been initialized
    print(f'init distributed in rank {torch.distributed.get_rank()}')


def get_dist_info() -> Tuple[int, int]:
    """Get the distributed information.

    This function returns the rank and world size of the distributed process.

    Returns:
        rank (int): The rank of the current process.
        world_size (int): The number of processes in the distributed group.
    """
    if dist.is_available():
        # Check if the distributed backend is initialized
        initialized = dist.is_initialized()
    else:
        # If the distributed backend is not available, set initialized to False
        initialized = False
    if initialized:
        # If the distributed backend is initialized, get the rank and world size
        rank = dist.get_rank()
        world_size = dist.get_world_size()
    else:
        # If the distributed backend is not initialized, set rank to 0 and world size to 1
        rank = 0
        world_size = 1
    return rank, world_size


def reduce_tensor(tensor, args):
    """
    Reduce the tensor across all GPUs in the distributed group.

    This function is used to get the mean of a tensor across all GPUs in the distributed group.
    It is used for accuracy kind.

    Args:
        tensor (Tensor): The tensor to be reduced.
        args (argparse.Namespace): The arguments from the command line.

    Returns:
        Tensor: The reduced tensor.
    """
    # Make a copy of the tensor
    rt = tensor.clone()
    # Reduce the tensor across all GPUs using the SUM operation
    torch.distributed.all_reduce(rt, op=torch.distributed.ReduceOp.SUM)
    # Divide the tensor by the world size to get the mean
    rt /= args.world_size
    return rt

def gather_tensor(tensor, args):
    """
    Gather tensors from all GPUs in the distributed group and concatenate them along the 0th dimension.

    Args:
        tensor (Tensor): The tensor to be gathered.
        args (argparse.Namespace): The arguments from the command line.

    Returns:
        Tensor: The concatenated tensor.
    """
    # Make a list to store the tensors from all GPUs
    output_tensors = [tensor.clone() for _ in range(args.world_size)]
    # Gather the tensors from all GPUs using the ALLGATHER operation
    torch.distributed.all_gather(output_tensors, tensor)
    # Concatenate the tensors along the 0th dimension
    concat = torch.cat(output_tensors, dim=0)
    return concat
