"""Base configuration file."""
import sys

import numpy as np
from ml_collections import config_dict

# parent directory
sys.path.append("..")

from utils import constants


class Config(config_dict.ConfigDict):
    """Base config file.

    Attributes:
        data_dir (str): path to the data directory
        subject_id (str): the subject id
        multi_echo (str): flag for echo structure 
            (auto, single_echo, single_echo_2, multi_echo, or multi_echo_2)
        patient_demographics (bool): flag whether to write demographics to MRD header
        patient_height_mm (float): manual input for patient height in mm (optional)
        patient_weight_kg (float): manual input for patient weight in kg (optional)
        patient_age (int): manual input for patient age in years (optional)
        patient_sex (str): manual input for patient gender (optional)
            NONE (default, uses twix header), FEMALE, MALE, OTHER
    """

    def __init__(self):
        """Initialize config parameters."""
        super().__init__()
        self.data_dir = ""
        self.subject_id = "test"
        self.multi_echo = "auto"
        self.patient_demographics = False

        # Manual demographics input (optional), default values prompt usage of twix header
        self.patient_height_mm = np.nan # e.g., 1750.0 (mm, not cm)
        self.patient_weight_kg = np.nan # e.g., 70.0 (kg)
        self.patient_age = np.nan       # e.g., 45 (years)
        self.patient_sex = constants.PatientSexKey.NONE.value # .FEMALE / .MALE / .OTHER

        # Load parameters in config
        self.recon = Recon()
        self.calibration = Calibration()
        self.dixon = Dixon()
        self.proton = Proton()


class Recon(object):
    """Define dixon and proton image reconstruction configurations.

    Attributes:
        recon_size (int)
        matrix_size (int)
    """

    def __init__(self):
        """Initialize the reconstruction parameters."""
        self.recon_size = 64
        self.matrix_size = 128



class Calibration(object):
    """Define calibration sequence configurations.

    Attributes:
        num_gas_fids (int): number of gas FID acquisitions at end of sequence
    """

    def __init__(self):
        self._ = 0


class Dixon(object):
    """Define Dixon sequence configurations."""

    def __init__(self):
        self._ = 0
        self.gradient_delay_x = -5
        self.gradient_delay_y = -5
        self.gradient_delay_z = -5


class Proton(object):
    """Define proton sequence configurations."""

    def __init__(self):
        self._ = 0
        self.gradient_delay_x = -5
        self.gradient_delay_y = -5
        self.gradient_delay_z = -5


def get_config() -> config_dict.ConfigDict:
    """Return the config dict. This is a required function.

    Returns:
        a ml_collections.config_dict.ConfigDict
    """
    return Config()
