# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# SPDX-License-Identifier: BSD-3-Clause

import gymnasium as gym

from . import agents

gym.register(
    id="skyflies-v0",
    entry_point=f"{__name__}.skyflies_env:SkyfliesEnv",
    disable_env_checker=True,
    kwargs={
        "env_cfg_entry_point": f"{__name__}.skyflies_env_cfg:SkyfliesEnvCfg",
        "skrl_cfg_entry_point": f"{agents.__name__}:skrl_ppo_cfg.yaml",
    },
)

# Phase 1+ MARL variant: A drones in shared PhysX scene per env, MAPPO trained.
# Capstone replay gate keeps using skyflies-v0 (single-agent DirectRLEnv).
gym.register(
    id="skyflies-marl-v0",
    entry_point=f"{__name__}.skyflies_marl_env:SkyfliesMarlEnv",
    disable_env_checker=True,
    kwargs={
        "env_cfg_entry_point": f"{__name__}.skyflies_marl_env_cfg:SkyfliesMarlEnvCfg",
        "skrl_cfg_entry_point": f"{agents.__name__}:skrl_ppo_cfg.yaml",
        "skrl_mappo_cfg_entry_point": f"{agents.__name__}:skrl_mappo_cfg.yaml",
    },
)
