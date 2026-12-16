# Builds Assets/Scenes/ShelterCat.unity (built-in render pipeline) as YAML text,
# plus script .meta files, materials and the build-settings entry.
# Block layout copied from a working Unity 6.3 scene (disNUTZ SampleScene, 2026-12-15),
# minus the URP-only components.
# Run with plain Python: python build_scene.py
import os, re, uuid

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
A = os.path.join(ROOT, "Assets")

def path(*p):
    return os.path.join(ROOT, *p)

def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()

def write(p, text):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

def guid_of(meta_path):
    m = re.search(r"^guid: (\w+)", read(meta_path), re.M)
    assert m, meta_path
    return m.group(1)

def ensure_meta(asset_path, body):
    meta = asset_path + ".meta"
    if not os.path.exists(meta):
        write(meta, "fileFormatVersion: 2\nguid: %s\n%s" % (uuid.uuid4().hex, body))
    return guid_of(meta)

MONO_META = """MonoImporter:
  externalObjects: {}
  serializedVersion: 2
  defaultReferences: []
  executionOrder: 0
  icon: {instanceID: 0}
  userData:
  assetBundleName:
  assetBundleVariant:
"""
NATIVE_META = """NativeFormatImporter:
  externalObjects: {}
  mainObjectFileID: 2100000
  userData:
  assetBundleName:
  assetBundleVariant:
"""
DEFAULT_META = """DefaultImporter:
  externalObjects: {}
  userData:
  assetBundleName:
  assetBundleVariant:
"""

# ---------- scripts ----------
G_CAT = ensure_meta(path("Assets", "Scripts", "Cat.cs"), MONO_META)
G_TELL = ensure_meta(path("Assets", "Scripts", "CatTell.cs"), MONO_META)
G_MOVER = ensure_meta(path("Assets", "Scripts", "PlayerMover.cs"), MONO_META)
G_MEOW = guid_of(path("Assets", "Sounds", "Meow.wav.meta"))  # made by make_meow.py

# ---------- materials (Standard shader) ----------
MAT = """%%YAML 1.1
%%TAG !u! tag:unity3d.com,2011:
--- !u!21 &2100000
Material:
  serializedVersion: 8
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {fileID: 0}
  m_PrefabInstance: {fileID: 0}
  m_PrefabAsset: {fileID: 0}
  m_Name: %s
  m_Shader: {fileID: 46, guid: 0000000000000000f000000000000000, type: 0}
  m_Parent: {fileID: 0}
  m_ModifiedSerializedProperties: 0
  m_ValidKeywords: []
  m_InvalidKeywords: []
  m_LightmapFlags: 4
  m_EnableInstancingVariants: 0
  m_DoubleSidedGI: 0
  m_CustomRenderQueue: -1
  stringTagMap: {}
  disabledShaderPasses: []
  m_LockedProperties:
  m_SavedProperties:
    serializedVersion: 3
    m_TexEnvs: []
    m_Ints: []
    m_Floats:
    - _Glossiness: %s
    - _Metallic: 0
    m_Colors:
    - _Color: {r: %s, g: %s, b: %s, a: 1}
  m_BuildTextureStacks: []
  m_AllowLocking: 1
"""
mats = {
    "Floor":  (0.55, 0.62, 0.50, 0.1),   # soft green-grey shelter floor
    "Player": (0.20, 0.45, 0.90, 0.3),   # blue cube
    "Cat":    (1.00, 1.00, 1.00, 0.2),   # white (the Colour tell turns it red)
    "Dark":   (0.20, 0.18, 0.20, 0.2),   # ears and nose
}
G_MAT = {}
for name, (r, g, b, gloss) in mats.items():
    p = path("Assets", "Materials", name + ".mat")
    if not os.path.exists(p):
        write(p, MAT % (name, gloss, r, g, b))
    G_MAT[name] = ensure_meta(p, NATIVE_META)

# ---------- scene ----------
MESH = {"Plane": 10209, "Cube": 10202, "Capsule": 10208, "Sphere": 10207}

HEADER = """%YAML 1.1
%TAG !u! tag:unity3d.com,2011:
--- !u!29 &1
OcclusionCullingSettings:
  m_ObjectHideFlags: 0
  serializedVersion: 2
  m_OcclusionBakeSettings:
    smallestOccluder: 5
    smallestHole: 0.25
    backfaceThreshold: 100
  m_SceneGUID: 00000000000000000000000000000000
  m_OcclusionCullingData: {fileID: 0}
--- !u!104 &2
RenderSettings:
  m_ObjectHideFlags: 0
  serializedVersion: 10
  m_Fog: 0
  m_FogColor: {r: 0.5, g: 0.5, b: 0.5, a: 1}
  m_FogMode: 3
  m_FogDensity: 0.01
  m_LinearFogStart: 0
  m_LinearFogEnd: 300
  m_AmbientSkyColor: {r: 0.212, g: 0.227, b: 0.259, a: 1}
  m_AmbientEquatorColor: {r: 0.114, g: 0.125, b: 0.133, a: 1}
  m_AmbientGroundColor: {r: 0.047, g: 0.043, b: 0.035, a: 1}
  m_AmbientIntensity: 1
  m_AmbientMode: 0
  m_SubtractiveShadowColor: {r: 0.42, g: 0.478, b: 0.627, a: 1}
  m_SkyboxMaterial: {fileID: 10304, guid: 0000000000000000f000000000000000, type: 0}
  m_HaloStrength: 0.5
  m_FlareStrength: 1
  m_FlareFadeSpeed: 3
  m_HaloTexture: {fileID: 0}
  m_SpotCookie: {fileID: 10001, guid: 0000000000000000e000000000000000, type: 0}
  m_DefaultReflectionMode: 0
  m_DefaultReflectionResolution: 128
  m_ReflectionBounces: 1
  m_ReflectionIntensity: 1
  m_CustomReflection: {fileID: 0}
  m_Sun: {fileID: 0}
  m_IndirectSpecularColor: {r: 0.18028378, g: 0.22571412, b: 0.30692285, a: 1}
  m_UseRadianceAmbientProbe: 0
--- !u!157 &3
LightmapSettings:
  m_ObjectHideFlags: 0
  serializedVersion: 12
  m_GISettings:
    serializedVersion: 2
    m_BounceScale: 1
    m_IndirectOutputScale: 1
    m_AlbedoBoost: 1
    m_EnvironmentLightingMode: 0
    m_EnableBakedLightmaps: 0
    m_EnableRealtimeLightmaps: 0
  m_LightmapEditorSettings:
    serializedVersion: 12
    m_Resolution: 2
    m_BakeResolution: 40
    m_AtlasSize: 1024
    m_AO: 0
    m_AOMaxDistance: 1
    m_CompAOExponent: 1
    m_CompAOExponentDirect: 0
    m_ExtractAmbientOcclusion: 0
    m_Padding: 2
    m_LightmapParameters: {fileID: 0}
    m_LightmapsBakeMode: 1
    m_TextureCompression: 1
    m_ReflectionCompression: 2
    m_MixedBakeMode: 2
    m_BakeBackend: 1
    m_PVRSampling: 1
    m_PVRDirectSampleCount: 32
    m_PVRSampleCount: 512
    m_PVRBounces: 2
    m_PVREnvironmentSampleCount: 256
    m_PVREnvironmentReferencePointCount: 2048
    m_PVRFilteringMode: 1
    m_PVRDenoiserTypeDirect: 1
    m_PVRDenoiserTypeIndirect: 1
    m_PVRDenoiserTypeAO: 1
    m_PVRFilterTypeDirect: 0
    m_PVRFilterTypeIndirect: 0
    m_PVRFilterTypeAO: 0
    m_PVREnvironmentMIS: 1
    m_PVRCulling: 1
    m_PVRFilteringGaussRadiusDirect: 1
    m_PVRFilteringGaussRadiusIndirect: 5
    m_PVRFilteringGaussRadiusAO: 2
    m_PVRFilteringAtrousPositionSigmaDirect: 0.5
    m_PVRFilteringAtrousPositionSigmaIndirect: 2
    m_PVRFilteringAtrousPositionSigmaAO: 1
    m_ExportTrainingData: 0
    m_TrainingDataDestination: TrainingData
    m_LightProbeSampleCountMultiplier: 4
  m_LightingDataAsset: {fileID: 0}
  m_LightingSettings: {fileID: 0}
--- !u!196 &4
NavMeshSettings:
  serializedVersion: 2
  m_ObjectHideFlags: 0
  m_BuildSettings:
    serializedVersion: 3
    agentTypeID: 0
    agentRadius: 0.5
    agentHeight: 2
    agentSlope: 45
    agentClimb: 0.4
    ledgeDropHeight: 0
    maxJumpAcrossDistance: 0
    minRegionArea: 2
    manualCellSize: 0
    cellSize: 0.16666667
    manualTileSize: 0
    tileSize: 256
    buildHeightMesh: 0
    maxJobWorkers: 0
    preserveTilesOutsideBounds: 0
    debug:
      m_Flags: 0
  m_NavMeshData: {fileID: 0}
"""

COMMON = """  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {fileID: 0}
  m_PrefabInstance: {fileID: 0}
  m_PrefabAsset: {fileID: 0}
"""

blocks = []
roots = []
next_id = [7310000]  # private fileID range for this project

def new_id():
    next_id[0] += 1
    return next_id[0]

def v3(v):
    return "{x: %s, y: %s, z: %s}" % v

def game_object(go, comps, name, tag="Untagged"):
    lines = "".join("  - component: {fileID: %d}\n" % c for c in comps)
    blocks.append("--- !u!1 &%d\nGameObject:\n%s  serializedVersion: 6\n  m_Component:\n%s"
                  "  m_Layer: 0\n  m_Name: %s\n  m_TagString: %s\n  m_Icon: {fileID: 0}\n"
                  "  m_NavMeshLayer: 0\n  m_StaticEditorFlags: 0\n  m_IsActive: 1\n"
                  % (go, COMMON, lines, name, tag))

def transform(tid, go, pos, rot=(0, 0, 0, 1), scale=(1, 1, 1), euler=(0, 0, 0), father=0, children=()):
    ch = "".join("\n  - {fileID: %d}" % c for c in children) if children else " []"
    blocks.append("--- !u!4 &%d\nTransform:\n%s  m_GameObject: {fileID: %d}\n  serializedVersion: 2\n"
                  "  m_LocalRotation: {x: %s, y: %s, z: %s, w: %s}\n  m_LocalPosition: %s\n"
                  "  m_LocalScale: %s\n  m_ConstrainProportionsScale: 0\n  m_Children:%s\n"
                  "  m_Father: {fileID: %d}\n  m_LocalEulerAnglesHint: %s\n"
                  % (tid, COMMON, go, rot[0], rot[1], rot[2], rot[3], v3(pos), v3(scale), ch, father, v3(euler)))
    if father == 0:
        roots.append(tid)

def mesh(go, kind, mat):
    mf, mr = new_id(), new_id()
    blocks.append("--- !u!33 &%d\nMeshFilter:\n%s  m_GameObject: {fileID: %d}\n"
                  "  m_Mesh: {fileID: %d, guid: 0000000000000000e000000000000000, type: 0}\n"
                  % (mf, COMMON, go, MESH[kind]))
    blocks.append("--- !u!23 &%d\nMeshRenderer:\n%s  m_GameObject: {fileID: %d}\n  m_Enabled: 1\n"
                  "  m_CastShadows: 1\n  m_ReceiveShadows: 1\n  m_DynamicOccludee: 1\n  m_StaticShadowCaster: 0\n"
                  "  m_MotionVectors: 1\n  m_LightProbeUsage: 1\n  m_ReflectionProbeUsage: 1\n  m_RayTracingMode: 2\n"
                  "  m_RayTraceProcedural: 0\n  m_RenderingLayerMask: 1\n  m_RendererPriority: 0\n  m_Materials:\n"
                  "  - {fileID: 2100000, guid: %s, type: 2}\n  m_StaticBatchInfo:\n    firstSubMesh: 0\n"
                  "    subMeshCount: 0\n  m_StaticBatchRoot: {fileID: 0}\n  m_ProbeAnchor: {fileID: 0}\n"
                  "  m_LightProbeVolumeOverride: {fileID: 0}\n  m_ScaleInLightmap: 1\n  m_ReceiveGI: 1\n"
                  "  m_PreserveUVs: 0\n  m_IgnoreNormalsForChartDetection: 0\n  m_ImportantGI: 0\n"
                  "  m_StitchLightmapSeams: 1\n  m_SelectedEditorRenderState: 3\n  m_MinimumChartSize: 4\n"
                  "  m_AutoUVMaxDistance: 0.5\n  m_AutoUVMaxAngle: 89\n  m_LightmapParameters: {fileID: 0}\n"
                  "  m_SortingLayerID: 0\n  m_SortingLayer: 0\n  m_SortingOrder: 0\n"
                  "  m_AdditionalVertexStreams: {fileID: 0}\n" % (mr, COMMON, go, G_MAT[mat]))
    return [mf, mr]

def script(mid, go, guid, cls, fields):
    blocks.append("--- !u!114 &%d\nMonoBehaviour:\n%s  m_GameObject: {fileID: %d}\n  m_Enabled: 1\n"
                  "  m_EditorHideFlags: 0\n  m_Script: {fileID: 11500000, guid: %s, type: 3}\n  m_Name: \n"
                  "  m_EditorClassIdentifier: Assembly-CSharp::%s\n%s" % (mid, COMMON, go, guid, cls, fields))

def simple(kind, name, pos, scale, mat, father=0, euler=(0, 0, 0)):
    go, tid = new_id(), new_id()
    comps = mesh(go, kind, mat)
    game_object(go, [tid] + comps, name)
    transform(tid, go, pos, scale=scale, father=father, euler=euler)
    return go, tid

# Main Camera: looks down at the 20 x 20 floor from the player's side.
cam_go, cam_t, cam_c, cam_l = new_id(), new_id(), new_id(), new_id()
game_object(cam_go, [cam_t, cam_c, cam_l], "Main Camera", "MainCamera")
blocks.append("--- !u!20 &%d\nCamera:\n%s  m_GameObject: {fileID: %d}\n  m_Enabled: 1\n  serializedVersion: 2\n"
              "  m_ClearFlags: 1\n  m_BackGroundColor: {r: 0.19215687, g: 0.3019608, b: 0.4745098, a: 0}\n"
              "  m_projectionMatrixMode: 1\n  m_GateFitMode: 2\n  m_FOVAxisMode: 0\n  m_Iso: 200\n"
              "  m_ShutterSpeed: 0.005\n  m_Aperture: 16\n  m_FocusDistance: 10\n  m_FocalLength: 50\n"
              "  m_BladeCount: 5\n  m_Curvature: {x: 2, y: 11}\n  m_BarrelClipping: 0.25\n  m_Anamorphism: 0\n"
              "  m_SensorSize: {x: 36, y: 24}\n  m_LensShift: {x: 0, y: 0}\n  m_NormalizedViewPortRect:\n"
              "    serializedVersion: 2\n    x: 0\n    y: 0\n    width: 1\n    height: 1\n"
              "  near clip plane: 0.3\n  far clip plane: 1000\n  field of view: 60\n  orthographic: 0\n"
              "  orthographic size: 5\n  m_Depth: -1\n  m_CullingMask:\n    serializedVersion: 2\n"
              "    m_Bits: 4294967295\n  m_RenderingPath: -1\n  m_TargetTexture: {fileID: 0}\n"
              "  m_TargetDisplay: 0\n  m_TargetEye: 3\n  m_HDR: 1\n  m_AllowMSAA: 1\n"
              "  m_AllowDynamicResolution: 0\n  m_ForceIntoRT: 0\n  m_OcclusionCulling: 1\n"
              "  m_StereoConvergence: 10\n  m_StereoSeparation: 0.022\n" % (cam_c, COMMON, cam_go))
blocks.append("--- !u!81 &%d\nAudioListener:\n%s  m_GameObject: {fileID: %d}\n  m_Enabled: 1\n"
              % (cam_l, COMMON, cam_go))
# 55 degrees down around X: (sin 27.5, 0, 0, cos 27.5)
transform(cam_t, cam_go, (0, 15, -13), rot=(0.4617486, 0, 0, 0.8870108), euler=(55, 0, 0))

# Directional Light
li_go, li_t, li_c = new_id(), new_id(), new_id()
game_object(li_go, [li_t, li_c], "Directional Light")
blocks.append("--- !u!108 &%d\nLight:\n%s  m_GameObject: {fileID: %d}\n  m_Enabled: 1\n  serializedVersion: 11\n"
              "  m_Type: 1\n  m_Color: {r: 1, g: 0.95686275, b: 0.8392157, a: 1}\n  m_Intensity: 1\n  m_Range: 10\n"
              "  m_SpotAngle: 30\n  m_InnerSpotAngle: 21.80208\n  m_CookieSize: 10\n  m_Shadows:\n    m_Type: 2\n"
              "    m_Resolution: -1\n    m_CustomResolution: -1\n    m_Strength: 1\n    m_Bias: 0.05\n"
              "    m_NormalBias: 0.4\n    m_NearPlane: 0.2\n    m_CullingMatrixOverride:\n"
              "      e00: 1\n      e01: 0\n      e02: 0\n      e03: 0\n      e10: 0\n      e11: 1\n      e12: 0\n"
              "      e13: 0\n      e20: 0\n      e21: 0\n      e22: 1\n      e23: 0\n      e30: 0\n      e31: 0\n"
              "      e32: 0\n      e33: 1\n    m_UseCullingMatrixOverride: 0\n  m_Cookie: {fileID: 0}\n"
              "  m_DrawHalo: 0\n  m_Flare: {fileID: 0}\n  m_RenderMode: 0\n  m_CullingMask:\n"
              "    serializedVersion: 2\n    m_Bits: 4294967295\n  m_RenderingLayerMask: 1\n  m_Lightmapping: 4\n"
              "  m_LightShadowCasterMode: 0\n  m_AreaSize: {x: 1, y: 1}\n  m_BounceIntensity: 1\n"
              "  m_ColorTemperature: 6570\n  m_UseColorTemperature: 0\n"
              "  m_BoundingSphereOverride: {x: 0, y: 0, z: 0, w: 0}\n  m_UseBoundingSphereOverride: 0\n"
              "  m_UseViewFrustumForShadowCasterCull: 1\n  m_ForceVisible: 0\n  m_ShadowRadius: 0\n"
              "  m_ShadowAngle: 0\n" % (li_c, COMMON, li_go))
transform(li_t, li_go, (0, 3, 0), rot=(0.40821788, -0.23456968, 0.10938163, 0.8754261), euler=(50, -30, 0))

# Floor: a Plane scaled to 2 (20 x 20 units, x and z from -10 to 10).
simple("Plane", "Floor", (0, 0, 0), (2, 1, 2), "Floor")

# Player: a Cube moved with WASD.
pl_go, pl_t, pl_s = new_id(), new_id(), new_id()
pl_mesh = mesh(pl_go, "Cube", "Player")
game_object(pl_go, [pl_t] + pl_mesh + [pl_s], "Player")
transform(pl_t, pl_go, (0, 0.5, -6))
script(pl_s, pl_go, G_MOVER, "PlayerMover", "  speed: 5\n")

# Cat: an empty root that moves (Cat + CatTell + AudioSource), with a Body capsule you see.
cat_go, cat_t, cat_s, tell_s, cat_a = new_id(), new_id(), new_id(), new_id(), new_id()
body_go, body_t = new_id(), new_id()
body_mesh = mesh(body_go, "Capsule", "Cat")
game_object(body_go, [body_t] + body_mesh, "Body")
# Capsule is 2 tall; scale 0.6 x 0.5 x 0.6 makes it 1 tall, so y 0.5 sits it on the floor.
nose_go, nose_t = simple("Sphere", "Nose", (0, 0.35, 0.5), (0.35, 0.4, 0.35), "Dark", father=body_t)
earL_go, earL_t = simple("Cube", "Ear L", (-0.25, 0.95, 0.1), (0.25, 0.35, 0.15), "Dark", father=body_t, euler=(0, 0, 0))
earR_go, earR_t = simple("Cube", "Ear R", (0.25, 0.95, 0.1), (0.25, 0.35, 0.15), "Dark", father=body_t, euler=(0, 0, 0))
transform(body_t, body_go, (0, 0.5, 0), scale=(0.6, 0.5, 0.6), father=cat_t, children=(nose_t, earL_t, earR_t))

game_object(cat_go, [cat_t, cat_s, tell_s, cat_a], "Cat")
transform(cat_t, cat_go, (0, 0, 4), children=(body_t,))
script(cat_s, cat_go, G_CAT, "Cat",
       "  card: 0\n  player: {fileID: %d}\n  speed: 1.5\n  noticeDist: 6\n  fleeDist: 1\n"
       "  minWait: 1\n  maxWait: 3\n  loadedCard: 0\n" % pl_t)
script(tell_s, cat_go, G_TELL, "CatTell",
       "  tell: 0\n  body: {fileID: %d}\n  voice: {fileID: %d}\n"
       "  meow: {fileID: 8300000, guid: %s, type: 3}\n"
       "  calmColour: {r: 1, g: 1, b: 1, a: 1}\n  fleeColour: {r: 1, g: 0, b: 0, a: 1}\n"
       "  puffedSize: 1.4\n  hopHeight: 0.3\n  hopSpeed: 8\n  meowCooldown: 2\n" % (body_t, cat_a, G_MEOW))
blocks.append("--- !u!82 &%d\nAudioSource:\n%s  m_GameObject: {fileID: %d}\n  m_Enabled: 1\n"
              "  serializedVersion: 4\n  OutputAudioMixerGroup: {fileID: 0}\n  m_audioClip: {fileID: 0}\n"
              "  m_PlayOnAwake: 0\n  m_Volume: 1\n  m_Pitch: 1\n  Loop: 0\n  Mute: 0\n  Spatialize: 0\n"
              "  SpatializePostEffects: 0\n  Priority: 128\n  DopplerLevel: 1\n  MinDistance: 1\n"
              "  MaxDistance: 500\n  Pan2D: 0\n  rolloffMode: 0\n  BypassEffects: 0\n"
              "  BypassListenerEffects: 0\n  BypassReverbZones: 0\n" % (cat_a, COMMON, cat_go))

roots_text = "".join("  - {fileID: %d}\n" % r for r in roots)
scene = HEADER + "".join(blocks) + ("--- !u!1660057539 &9223372036854775807\nSceneRoots:\n"
                                    "  m_ObjectHideFlags: 0\n  m_Roots:\n%s" % roots_text)

# Checks before the single write.
ids = re.findall(r"^--- !u!\d+ &(\d+)", scene, re.M)
assert len(ids) == len(set(ids)), "duplicate fileIDs"
local = set(ids)
for ref in re.findall(r"\{fileID: (\d+)\}", scene):
    assert ref == "0" or ref in local, "dangling reference " + ref
assert len(roots) == 5, roots  # camera, light, floor, player, cat
assert "﻿" not in scene

scene_path = path("Assets", "Scenes", "ShelterCat.unity")
write(scene_path, scene)
G_SCENE = ensure_meta(scene_path, DEFAULT_META)

# Build settings: ShelterCat as scene 0.
bs_path = path("ProjectSettings", "EditorBuildSettings.asset")
bs = read(bs_path)
if "ShelterCat.unity" not in bs:
    assert bs.count("  m_Scenes: []") == 1
    bs = bs.replace("  m_Scenes: []", "  m_Scenes:\n  - enabled: 1\n    path: Assets/Scenes/ShelterCat.unity\n"
                    "    guid: %s" % G_SCENE)
    assert "ShelterCat.unity" in bs
    write(bs_path, bs)

print("scene done:", scene_path, "-", len(ids), "objects,", len(roots), "roots")
