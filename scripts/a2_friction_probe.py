import cv2
from isaaclab.app import AppLauncher
import torch
import argparse
p=argparse.ArgumentParser(); AppLauncher.add_app_launcher_args(p); args=p.parse_args(); args.enable_cameras=True
app=AppLauncher(args).app
from isaaclab.managers import EventTermCfg, SceneEntityCfg
from isaaclab.envs import mdp
from robolab.registrations.droid.auto_env_registrations_jointpos import auto_register_droid_envs
auto_register_droid_envs()
from robolab.core.environments.runtime import create_env
for label, events in [('base',None),('low',{'friction':EventTermCfg(func=mdp.randomize_rigid_body_material,mode='startup',params={'asset_cfg':SceneEntityCfg('banana'),'static_friction_range':(0.05,0.05),'dynamic_friction_range':(0.05,0.05),'restitution_range':(0,0),'num_buckets':1})})]:
 env,cfg=create_env('BananaInBowlTask',num_envs=1,events=events)
 obj=env.scene['banana']; before=obj.data.root_pos_w.clone();
 if label=='low':
  print('low_materials',obj.root_physx_view.get_material_properties().cpu().tolist())
 obj.write_root_velocity_to_sim(torch.tensor([[1.0,0,0,0,0,0]],device=env.device))
 import torch
 action=torch.zeros((1,env.action_manager.total_action_dim),device=env.device)
 for _ in range(60): env.step(action)
 after=obj.data.root_pos_w.clone(); print(label,'pos0',before.cpu().tolist(),'pos60',after.cpu().tolist(),'delta',float(torch.linalg.norm(after-before)))
 if label=='low':
  print('low_materials_after',obj.root_physx_view.get_material_properties().cpu().tolist())
 env.close()
app.close()
