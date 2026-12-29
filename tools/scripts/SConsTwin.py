import re
import SCons
import SCons.Action

def GetSConsVersion():
    m = re.match(r'(\d+)\.(\d+)(?:\.(\d+))?', SCons.__version__)
    if not m:
        return (0, 0, 0)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3) or 0))

def GetDefEnv():
    import SCons.Defaults
    return SCons.Defaults.DefaultEnvironment()

def IsSConsLE_0_96(env):
    """ Is SCons version <= 0.96 """
    ver = GetSConsVersion()
    return (ver[0], ver[1]) <= (0, 96)

def IsSConsVersionGE(triple):
    return GetSConsVersion() >= tuple(triple)

def MakeGenAction(function, strfunction=None):
    # official way to create Action generator
    kw = {}
    if strfunction:
        kw['strfunction'] = strfunction
    return SCons.Action.Action(function, generator=1, **kw)
