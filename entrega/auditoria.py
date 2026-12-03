from pathlib import Path
import sys

import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.preprocessing import StandardScaler

base = Path(__file__).resolve().parent
out = base / "salidas"
out.mkdir(exist_ok=True)
df = pd.read_csv(base / "datos_vigas_test08.csv")
ids = df.beam_id
X = df[["L_m", "b_m", "h_m", "E_Pa", "P_N"]]
assert ids.nunique() == 12 and ids.value_counts().eq(5).all()
assert not df.duplicated(["beam_id", "case_id"]).any()
assert (X > 0).all().all() and np.isfinite(X).all().all()
assert np.isfinite(df.delta_mm).all()

# Reconstrucción de la partición original solo para diagnosticar solapamiento.
a, b = train_test_split(df.index, test_size=.2, random_state=7)
original = sorted(set(ids.iloc[a]) & set(ids.iloc[b]))

split = GroupShuffleSplit(n_splits=1, test_size=.2, random_state=7)
train, test = next(split.split(X, groups=ids))
assert set(ids.iloc[train]).isdisjoint(ids.iloc[test])
particion = df[["beam_id", "case_id"]].copy()
particion["conjunto"] = "train"
particion.loc[test, "conjunto"] = "test"
particion.to_csv(out / "particion.csv", index=False)

scaler = StandardScaler().fit(X.iloc[train])
X_train = scaler.transform(X.iloc[train])
X_test = scaler.transform(X.iloc[test])
np.testing.assert_allclose(scaler.mean_, X.iloc[train].mean())
assert scaler.n_samples_seen_ == len(train)
pd.DataFrame({"variable": X.columns, "media_train": scaler.mean_,
              "escala_train": scaler.scale_}).to_csv(out / "escalamiento.csv", index=False)

# Referencia analítica en unidades físicas originales.
v = df.iloc[test].copy()
inercia = v.b_m * v.h_m**3 / 12
v["EB_mm"] = 1000 * v.P_N * v.L_m**3 / (3 * v.E_Pa * inercia)
error = v.EB_mm - v.delta_mm
v["error_abs_mm"] = error.abs()
v[["beam_id", "case_id", "delta_mm", "EB_mm", "error_abs_mm"]].to_csv(
    out / "referencia_test.csv", index=False)
por_viga = v.groupby("beam_id").error_abs_mm.mean().rename("MAE_mm")
por_viga.to_csv(out / "mae_por_viga.csv")
resumen = "\n".join([
    f"Original: {len(original)} vigas compartidas: {', '.join(original)}",
    f"Train ({len(train)} filas): {', '.join(sorted(set(ids.iloc[train])))}",
    f"Test ({len(test)} filas): {', '.join(sorted(set(ids.iloc[test])))}",
    f"Vigas compartidas tras corregir: 0. Filas usadas por scaler: {scaler.n_samples_seen_}",
    f"MAE = {error.abs().mean():.6f} mm; RMSE = {np.sqrt((error**2).mean()):.6f} mm",
    por_viga.to_string(),
    f"Python {sys.version.split()[0]}, pandas {pd.__version__}, numpy {np.__version__}, scikit-learn {sklearn.__version__}",
])
(out / "control.txt").write_text(resumen + "\n", encoding="utf-8")
print(resumen)
