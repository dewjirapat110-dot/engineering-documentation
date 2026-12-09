## First Prototype

*INITIAL PARAMETER*


```c
  .param VIN=3.7
  .param LVAL=82u
  .param CIN=220u
  .param COUT=100u
  .param RLOAD=48
  .param FS=100k
  .param DUTY=0.7379
```



## MOSFET MODEL

```c
 .model IRLZ44N_APPROX VDMOS
   (
  + Vto=1.5 Kp=20
  + Rd=15m Rs=5m Rg=2
  + Cgs=1500p Cgdmax=1000p
  + Cgdmin=100p Cjo=400p
  + Is=1n Bv=55 Ibv=250u
  + )
```

## COLLECTING DATA

```c
  .meas tran VOUT_AVG AVG V(out) FROM 40m TO 50m
  .meas tran VOUT_PP PP V(out) FROM 40m TO 50m
  .meas tran IL_AVG AVG I(L1) FROM 40m TO 50m
  .meas tran IL_MAX MAX I(L1) FROM 40m TO 50m
  .meas tran IL_MIN MIN I(L1) FROM 40m TO 50m
  .meas tran IL_PP PP I(L1) FROM 40m TO 50m
  .meas tran IL_RIPPLE_PCT PARAM 100*IL_PP/IL_AVG
```


![Circuit Schematic](images/exp-01-schematic.png)




