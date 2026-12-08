import difflib
def compare_texts(old:str,new:str)->list[str]:return list(difflib.unified_diff((old or "").splitlines(),(new or "").splitlines(),fromfile="previous",tofile="current",lineterm=""))
