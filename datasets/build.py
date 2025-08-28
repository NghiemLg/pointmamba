from utils import registry

DATASETS = registry.Registry('dataset')


def build_dataset_from_cfg(cfg, default_args=None):
    """
    Build a dataset, defined by `dataset_name` in `cfg`.

    Args:
        cfg (eDICT): Configuration dictionary. It should contain the key "NAME"
            specifying the dataset name.
        default_args (dict, optional): Default arguments to update the config.

    Returns:
        Dataset: a constructed dataset specified by dataset_name.
    """
    return DATASETS.build(cfg, default_args=default_args)
