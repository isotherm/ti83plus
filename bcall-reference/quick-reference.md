# TI-83 Plus · OS 1.16 BCALL quick reference

[Detailed reference](README.md) · [Monochrome TI-84 Plus 2.53MP](ti84plus/README.md) · [Terminology](terminology.md) · [Open questions](review.md) · [Application tests](applications.md)

Find a task or RAM name on this page, then follow the selector for programming context, inputs, examples and evidence. The ROM address opens the callers of that implementation on OS 1.16 and boot 1.00. Provenance lists the sources that use the displayed spelling after removing leading underscores. Research identifies names assigned in this project. See [source conventions](README.md#provenance).

The result column describes the strongest checked exit for the listed test cases. A return can still have untested branches. A transfer can be the intended result, for instance when the monitor takes over. A checkpoint confirms behavior only up to a particular instruction.

[$40xx](quick-reference.md#q40) · [$41xx](quick-reference.md#q41) · [$42xx](quick-reference.md#q42) · [$43xx](quick-reference.md#q43) · [$44xx](quick-reference.md#q44) · [$45xx](quick-reference.md#q45) · [$46xx](quick-reference.md#q46) · [$47xx](quick-reference.md#q47) · [$48xx](quick-reference.md#q48) · [$49xx](quick-reference.md#q49) · [$4Axx](quick-reference.md#q4A) · [$4Bxx](quick-reference.md#q4B) · [$4Cxx](quick-reference.md#q4C) · [$4Dxx](quick-reference.md#q4D) · [$4Exx](quick-reference.md#q4E) · [$4Fxx](quick-reference.md#q4F) · [$50xx](quick-reference.md#q50) · [$80xx](quick-reference.md#q80)

<a id="q40"></a>
## $40xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4000](calls/40.md#s4000) | [00:25CF](rom.md#p0025CF) | `JErrorNo` | TI, TI SDK, WikiTI, Wilson | Error handler | Resume error processing with the saved error number and restore the caller’s stack state. |
| [$4003](calls/40.md#s4003) | [1B:77C6](rom.md#p1B77C6) | `FontHook` | WikiTI, Wilson | Return | Check the font hook before drawing a character. |
| [$4006](calls/40.md#s4006) | [1B:7767](rom.md#p1B7767) | `LocalizeHook` | WikiTI | Return | Check the localization hook used to translate displayed text. |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | `LdHLind` | TI | Return | Read a little-endian word from the address in HL and put it in HL. |
| [$400C](calls/40.md#s400C) | [00:1996](rom.md#p001996) | `CpHLDE` | TI, TI SDK, WikiTI, Wilson | Return | Compare HL with DE as unsigned words. Carry means HL is smaller and Z means they are equal. |
| [$400F](calls/40.md#s400F) | [00:01AD](rom.md#p0001AD) | `DivHLBy10` | TI, TI SDK, WikiTI, Wilson | Return | Divide HL by ten, leaving the quotient in HL and remainder in A. |
| [$4012](calls/40.md#s4012) | [00:01AF](rom.md#p0001AF) | `DivHLByA` | TI, TI SDK, WikiTI, Wilson | Return | Divide HL by A. See the divisor limit before using large divisors. |
| [$4015](calls/40.md#s4015) | [00:02B3](rom.md#p0002B3) | `KbdScan` | WikiTI | Return | Scan the keyboard and update the key debounce state. |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | `GetCSC` | TI, TI SDK, WikiTI, Wilson | Return | Read and clear the pending keyboard scan code. |
| [$401B](calls/40.md#s401B) | [00:03C5](rom.md#p0003C5) | `coorMon` | WikiTI, Wilson | [Monitor](live.md#monitor) | Prepare the monitor for keyboard input. |
| [$401E](calls/40.md#s401E) | [00:03CF](rom.md#p0003CF) | `Mon` | WikiTI, Wilson | [Monitor](live.md#monitor) | Enter the OS monitor’s key-processing loop. |
| [$4021](calls/40.md#s4021) | [00:0412](rom.md#p000412) | `MonForceKey` | WikiTI | [Monitor](live.md#monitor) | Enter the monitor with a key already supplied. |
| [$4024](calls/40.md#s4024) | [00:051A](rom.md#p00051A) | `SendKPress` | WikiTI | [Monitor](live.md#monitor) | Send a key to the current context’s main routine. |
| [$4027](calls/40.md#s4027) | [00:05F7](rom.md#p0005F7) | `JForceCmdNoChar` | TI, TI SDK, WikiTI, Wilson | [Monitor](live.md#monitor) | Switch to the command screen without forwarding a character. |
| [$402A](calls/40.md#s402A) | [00:05F8](rom.md#p0005F8) | `JForceCmd` | WikiTI, Wilson | [Monitor](live.md#monitor) | Switch to the command screen and forward the supplied key. |
| [$402D](calls/40.md#s402D) | [00:061D](rom.md#p00061D) | `sysErrHandler` | WikiTI, Wilson | [Monitor](live.md#monitor) | Recover from a system error by reentering the monitor on its saved stack. |
| [$4030](calls/40.md#s4030) | [00:062A](rom.md#p00062A) | `NewContext` | WikiTI | Return | Change the active screen context and clear the pending key. |
| [$4033](calls/40.md#s4033) | [00:063B](rom.md#p00063B) | `NewContext0` | WikiTI | Return | Switch to another screen and let it handle the pending key. |
| [$4036](calls/40.md#s4036) | [00:0742](rom.md#p000742) | `PPutAwayPrompt` | WikiTI | Return | Run the prompt and context cleanup callbacks. |
| [$4039](calls/40.md#s4039) | [00:074D](rom.md#p00074D) | `PPutAway` | WikiTI | Return | Check whether to put away the current prompt. |
| [$403C](calls/40.md#s403C) | [00:075B](rom.md#p00075B) | `PutAway` | TI, TI SDK, WikiTI | Return | Request cleanup of the current context. |
| [$403F](calls/40.md#s403F) | [00:0773](rom.md#p000773) | `SizeWind` | WikiTI | Return | Call the current context’s window-sizing routine. |
| [$4042](calls/40.md#s4042) | [00:0784](rom.md#p000784) | `ErrorEP` | WikiTI | Return | Call the active context’s error routine. |
| [$4045](calls/40.md#s4045) | [00:0798](rom.md#p000798) | `callMain` | WikiTI | Return | Call the active context’s main routine. |
| [$4048](calls/40.md#s4048) | [00:07B5](rom.md#p0007B5) | `monErrHand` | WikiTI, Wilson | [Monitor](live.md#monitor) | Set up the monitor’s error handler and resume monitor processing. |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | `AppInit` | TI, TI SDK, WikiTI, Wilson | Return | Install the application’s context callbacks from the table at HL. |
| [$404E](calls/40.md#s404E) | [00:09C5](rom.md#p0009C5) | `Initialize` | WikiTI | [Monitor](live.md#monitor) | Initialize system RAM. This overwrites the calling program in the tested RAM range. |
| [$4051](calls/40.md#s4051) | [00:0AA9](rom.md#p000AA9) | `LCD_BUSY` | TI, WikiTI | Return | Wait for the LCD controller to become ready. |
| [$4054](calls/40.md#s4054) | [00:0BD5](rom.md#p000BD5) | `Min` | TI, TI SDK, WikiTI, Wilson | Return | Return the smaller of OP1 and OP2 in OP1. |
| [$4057](calls/40.md#s4057) | [00:0BDE](rom.md#p000BDE) | `Max` | TI, TI SDK, WikiTI, Wilson | Return | Return the larger of OP1 and OP2 in OP1. |
| [$405A](calls/40.md#s405A) | [00:0BEC](rom.md#p000BEC) | `AbsO1PAbsO2` | TI, TI SDK, WikiTI | Return | Add the absolute values of OP1 and OP2. |
| [$405D](calls/40.md#s405D) | [00:0BF4](rom.md#p000BF4) | `Intgr` | TI, TI SDK, WikiTI | Return | Round OP1 down to the greatest integer no larger than the input. |
| [$4060](calls/40.md#s4060) | [00:0C0A](rom.md#p000C0A) | `Trunc` | TI, TI SDK, WikiTI, Wilson | Return | Discard the fractional part of OP1, rounding toward zero. |
| [$4063](calls/40.md#s4063) | [00:0C0E](rom.md#p000C0E) | `InvSub` | TI, TI SDK, WikiTI, Wilson | Return | Subtract OP1 from OP2 and put the difference in OP1. |
| [$4066](calls/40.md#s4066) | [00:0C13](rom.md#p000C13) | `Times2` | TI, TI SDK, WikiTI, Wilson | Return | Double OP1. |
| [$4069](calls/40.md#s4069) | [00:0C16](rom.md#p000C16) | `Plus1` | TI, TI SDK, WikiTI, Wilson | Return | Add one to OP1. |
| [$406C](calls/40.md#s406C) | [00:0C25](rom.md#p000C25) | `Minus1` | TI, TI SDK, WikiTI, Wilson | Return | Subtract one from OP1. |
| [$406F](calls/40.md#s406F) | [00:0C28](rom.md#p000C28) | `FPSub` | TI, TI SDK, WikiTI, Wilson | Return | Subtract OP2 from OP1. |
| [$4072](calls/40.md#s4072) | [00:0C2F](rom.md#p000C2F) | `FPAdd` | TI, TI SDK, WikiTI, Wilson | Return | Add OP2 to OP1. |
| [$4075](calls/40.md#s4075) | [00:0CFC](rom.md#p000CFC) | `DToR` | TI, TI SDK, WikiTI, Wilson | Return | Convert OP1 from degrees to radians. |
| [$4078](calls/40.md#s4078) | [00:0D05](rom.md#p000D05) | `RToD` | TI, TI SDK, WikiTI, Wilson | Return | Convert OP1 from radians to degrees. |
| [$407B](calls/40.md#s407B) | [00:0D0E](rom.md#p000D0E) | `Cube` | TI, TI SDK, WikiTI, Wilson | Return | Cube OP1. |
| [$407E](calls/40.md#s407E) | [00:0D13](rom.md#p000D13) | `TimesPt5` | TI, TI SDK, WikiTI, Wilson | Return | Halve OP1. |
| [$4081](calls/40.md#s4081) | [00:0D1B](rom.md#p000D1B) | `FPSquare` | TI, TI SDK, WikiTI, Wilson | Return | Square OP1. |
| [$4084](calls/40.md#s4084) | [00:0D1C](rom.md#p000D1C) | `FPMult` | TI, TI SDK, WikiTI, Wilson | Return | Multiply OP1 by OP2. |
| [$4087](calls/40.md#s4087) | [00:0E04](rom.md#p000E04) | `LJRND` | WikiTI, Wilson | Return | Left-justify the decimal mantissa of OP1 before rounding. |
| [$408A](calls/40.md#s408A) | [00:0E46](rom.md#p000E46) | `InvOP1SC` | TI, TI SDK, WikiTI, Wilson | Return | Negate both components in OP1 and OP2. |
| [$408D](calls/40.md#s408D) | [00:0E49](rom.md#p000E49) | `InvOP1S` | TI, TI SDK, WikiTI, Wilson | Return | Negate the real number in OP1. |
| [$4090](calls/40.md#s4090) | [00:0E59](rom.md#p000E59) | `InvOP2S` | TI, TI SDK, WikiTI, Wilson | Return | Negate the real number in OP2. |
| [$4093](calls/40.md#s4093) | [00:0E6F](rom.md#p000E6F) | `Frac` | TI, TI SDK, WikiTI | Return | Keep the signed fractional part of OP1. |
| [$4096](calls/40.md#s4096) | [00:0EC9](rom.md#p000EC9) | `FPRecip` | TI, TI SDK, WikiTI | Return | Replace OP1 with its reciprocal. |
| [$4099](calls/40.md#s4099) | [00:0ECD](rom.md#p000ECD) | `FPDiv` | TI, TI SDK, WikiTI | Return | Divide OP1 by OP2. |
| [$409C](calls/40.md#s409C) | [02:6CD3](rom.md#p026CD3) | `SqRoot` | TI, TI SDK, WikiTI, Wilson | Return | Take the square root of OP1. |
| [$409F](calls/40.md#s409F) | [02:6561](rom.md#p026561) | `RndGuard` | TI, TI SDK, WikiTI, Wilson | Return | Round OP1 using its guard digits. |
| [$40A2](calls/40.md#s40A2) | [02:657B](rom.md#p02657B) | `RnFx` | TI, TI SDK, WikiTI, Wilson | Return | Round OP1 according to the fixed-decimal setting. |
| [$40A5](calls/40.md#s40A5) | [00:0FAD](rom.md#p000FAD) | `Int` | TI, TI SDK, WikiTI | Return | Take the integer part of OP1 toward zero. |
| [$40A8](calls/40.md#s40A8) | [00:0FAF](rom.md#p000FAF) | `Round` | TI, TI SDK, WikiTI, Wilson | Return | Round OP1 to the number of decimal places in D. |
| [$40AB](calls/40.md#s40AB) | [02:6D98](rom.md#p026D98) | `LnX` | TI, TI SDK, WikiTI, Wilson | Return | Take the natural logarithm of OP1. |
| [$40AE](calls/40.md#s40AE) | [02:6DB1](rom.md#p026DB1) | `LogX` | TI, TI SDK, WikiTI, Wilson | Return | Take the base-ten logarithm of OP1. |
| [$40B1](calls/40.md#s40B1) | [00:0F96](rom.md#p000F96) | `LJNORND` | WikiTI, Wilson | Return | Normalize the mantissa without rounding. |
| [$40B4](calls/40.md#s40B4) | [02:6EF7](rom.md#p026EF7) | `EToX` | TI, TI SDK, Wilson | Return | Raise e to the power in OP1. |
| [$40B7](calls/40.md#s40B7) | [02:6F01](rom.md#p026F01) | `TenX` | TI, TI SDK, WikiTI, Wilson | Return | Raise ten to the power in OP1. |
| [$40BA](calls/40.md#s40BA) | [02:71D9](rom.md#p0271D9) | `SinCosRad` | TI, TI SDK, Wilson | Return | Compute sine and cosine together for an angle in radians. |
| [$40BD](calls/40.md#s40BD) | [02:71DD](rom.md#p0271DD) | `Sin` | TI, TI SDK, Wilson | Return | Compute the sine of OP1. |
| [$40C0](calls/40.md#s40C0) | [02:71E1](rom.md#p0271E1) | `Cos` | TI, TI SDK, WikiTI | Return | Compute the cosine of OP1. |
| [$40C3](calls/40.md#s40C3) | [02:71E5](rom.md#p0271E5) | `Tan` | TI, TI SDK, Wilson | Return | Compute the tangent of OP1. |
| [$40C6](calls/40.md#s40C6) | [02:74C1](rom.md#p0274C1) | `SinHCosH` | TI, TI SDK, Wilson | Return | Compute hyperbolic sine and cosine together. |
| [$40C9](calls/40.md#s40C9) | [02:74C5](rom.md#p0274C5) | `TanH` | TI, TI SDK, Wilson | Return | Compute the hyperbolic tangent of OP1. |
| [$40CC](calls/40.md#s40CC) | [02:74C9](rom.md#p0274C9) | `CosH` | TI, TI SDK | Return | Compute the hyperbolic cosine of OP1. |
| [$40CF](calls/40.md#s40CF) | [02:74CD](rom.md#p0274CD) | `SinH` | TI, TI SDK, Wilson | Return | Compute the hyperbolic sine of OP1. |
| [$40D2](calls/40.md#s40D2) | [02:7564](rom.md#p027564) | `ACosRad` | TI, TI SDK, Wilson | Return | Return the inverse cosine in radians. |
| [$40D5](calls/40.md#s40D5) | [02:756A](rom.md#p02756A) | `ATanRad` | TI, TI SDK, Wilson | Return | Return the inverse tangent in radians. |
| [$40D8](calls/40.md#s40D8) | [02:756F](rom.md#p02756F) | `ATan2Rad` | TI, TI SDK, WikiTI, Wilson | Return | Compute the angle of a vector in radians from both components, so the result distinguishes opposite quadrants. Set D to zero for the tested atan2(OP1, OP2) convention. |
| [$40DB](calls/40.md#s40DB) | [02:7575](rom.md#p027575) | `ASinRad` | TI, TI SDK, Wilson | Return | Return the inverse sine in radians. |
| [$40DE](calls/40.md#s40DE) | [02:757A](rom.md#p02757A) | `ACos` | TI, TI SDK, Wilson | Return | Compute inverse cosine in the current angle mode. |
| [$40E1](calls/40.md#s40E1) | [02:7584](rom.md#p027584) | `ATan` | TI, TI SDK, Wilson | Return | Compute inverse tangent in the current angle mode. |
| [$40E4](calls/40.md#s40E4) | [02:758C](rom.md#p02758C) | `ASin` | TI, TI SDK, Wilson | Return | Compute inverse sine in the current angle mode. |
| [$40E7](calls/40.md#s40E7) | [02:75E4](rom.md#p0275E4) | `ATan2` | TI, TI SDK, Wilson | Return | Compute the angle of a vector in the calculator’s current angle mode. Set D to zero for the tested atan2(OP1, OP2) convention. |
| [$40EA](calls/40.md#s40EA) | [02:77A4](rom.md#p0277A4) | `ATanH` | TI, TI SDK, Wilson | Return | Compute inverse hyperbolic tangent. |
| [$40ED](calls/40.md#s40ED) | [02:77F1](rom.md#p0277F1) | `ASinH` | TI, TI SDK, Wilson | Return | Compute inverse hyperbolic sine. |
| [$40F0](calls/40.md#s40F0) | [02:77FF](rom.md#p0277FF) | `ACosH` | TI, TI SDK, Wilson | Return | Compute inverse hyperbolic cosine. |
| [$40F3](calls/40.md#s40F3) | [02:4F82](rom.md#p024F82) | `PToR` | TI, TI SDK | Return | Convert radius and angle to Cartesian coordinates. |
| [$40F6](calls/40.md#s40F6) | [02:4FA0](rom.md#p024FA0) | `RToP` | TI, TI SDK, Wilson | Return | Convert Cartesian coordinates to radius and angle. |
| [$40F9](calls/40.md#s40F9) | [00:1091](rom.md#p001091) | `HLTimes9` | TI, TI SDK, Wilson | Return | Multiply HL by nine to convert an entry count to a byte count. |
| [$40FC](calls/40.md#s40FC) | [00:109B](rom.md#p00109B) | `CkOP1Cplx` | TI, TI SDK, Wilson | Return | Test whether OP1 has the complex type tag. |
| [$40FF](calls/40.md#s40FF) | [00:10A3](rom.md#p0010A3) | `CkOP1Real` | TI, TI SDK, Wilson | Return | Test whether OP1 has the Real type tag. |

<a id="q41"></a>
## $41xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4102](calls/41.md#s4102) | [02:6542](rom.md#p026542) | `Angle` | TI, TI SDK, Wilson | Return | Find the angle of the point with coordinates OP1 and OP2. |
| [$4105](calls/41.md#s4105) | [00:10B4](rom.md#p0010B4) | `COP1Set0` | TI, TI SDK, Wilson | Return | Set both components of the complex operand to zero. |
| [$4108](calls/41.md#s4108) | [00:10D7](rom.md#p0010D7) | `CpOP4OP3` | TI, TI SDK, Wilson | Return | Compare OP4 against OP3. |
| [$410B](calls/41.md#s410B) | [00:10DF](rom.md#p0010DF) | `Mov9OP2Cp` | TI, TI SDK, Wilson | Return | Load a nine-byte number from HL and compare OP1 with it. |
| [$410E](calls/41.md#s410E) | [00:10E4](rom.md#p0010E4) | `AbsO1O2Cp` | TI, TI SDK, Wilson | Return | Compare the magnitudes of OP1 and OP2. |
| [$4111](calls/41.md#s4111) | [00:10EA](rom.md#p0010EA) | `CpOP1OP2` | TI, TI SDK | Return | Compare OP1 against OP2. Carry indicates less than and Z indicates equality. |
| [$4114](calls/41.md#s4114) | [00:1140](rom.md#p001140) | `OP3ToOP4` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP3 into OP4, leaving OP3 intact. |
| [$4117](calls/41.md#s4117) | [00:1149](rom.md#p001149) | `OP1ToOP4` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP1 into OP4, leaving OP1 intact. |
| [$411A](calls/41.md#s411A) | [00:1152](rom.md#p001152) | `OP2ToOP4` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP2 into OP4, leaving OP2 intact. |
| [$411D](calls/41.md#s411D) | [00:115B](rom.md#p00115B) | `OP4ToOP2` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP4 into OP2, leaving OP4 intact. |
| [$4120](calls/41.md#s4120) | [00:1164](rom.md#p001164) | `OP3ToOP2` | TI, TI SDK | Return | Copy all 11 bytes of OP3 into OP2, leaving OP3 intact. |
| [$4123](calls/41.md#s4123) | [00:116C](rom.md#p00116C) | `OP1ToOP3` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP1 into OP3, leaving OP1 intact. |
| [$4126](calls/41.md#s4126) | [00:1174](rom.md#p001174) | `OP5ToOP2` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP5 into OP2, leaving OP5 intact. |
| [$4129](calls/41.md#s4129) | [00:117C](rom.md#p00117C) | `OP5ToOP6` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP5 into OP6, leaving OP5 intact. |
| [$412C](calls/41.md#s412C) | [00:1184](rom.md#p001184) | `OP5ToOP4` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP5 into OP4, leaving OP5 intact. |
| [$412F](calls/41.md#s412F) | [00:118C](rom.md#p00118C) | `OP1ToOP2` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP1 into OP2, leaving OP1 intact. |
| [$4132](calls/41.md#s4132) | [00:1194](rom.md#p001194) | `OP6ToOP2` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP6 into OP2, leaving OP6 intact. |
| [$4135](calls/41.md#s4135) | [00:119C](rom.md#p00119C) | `OP6ToOP1` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP6 into OP1, leaving OP6 intact. |
| [$4138](calls/41.md#s4138) | [00:11A1](rom.md#p0011A1) | `OP4ToOP1` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP4 into OP1, leaving OP4 intact. |
| [$413B](calls/41.md#s413B) | [00:11A6](rom.md#p0011A6) | `OP5ToOP1` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP5 into OP1, leaving OP5 intact. |
| [$413E](calls/41.md#s413E) | [00:11AB](rom.md#p0011AB) | `OP3ToOP1` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP3 into OP1, leaving OP3 intact. |
| [$4141](calls/41.md#s4141) | [00:11B0](rom.md#p0011B0) | `OP6ToOP5` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP6 into OP5, leaving OP6 intact. |
| [$4144](calls/41.md#s4144) | [00:11B5](rom.md#p0011B5) | `OP4ToOP5` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP4 into OP5, leaving OP4 intact. |
| [$4147](calls/41.md#s4147) | [00:11BD](rom.md#p0011BD) | `OP3ToOP5` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP3 into OP5, leaving OP3 intact. |
| [$414A](calls/41.md#s414A) | [00:11C5](rom.md#p0011C5) | `OP2ToOP5` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP2 into OP5, leaving OP2 intact. |
| [$414D](calls/41.md#s414D) | [00:11CD](rom.md#p0011CD) | `OP2ToOP6` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP2 into OP6, leaving OP2 intact. |
| [$4150](calls/41.md#s4150) | [00:11D5](rom.md#p0011D5) | `OP1ToOP6` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP1 into OP6, leaving OP1 intact. |
| [$4153](calls/41.md#s4153) | [00:11DD](rom.md#p0011DD) | `OP1ToOP5` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP1 into OP5, leaving OP1 intact. |
| [$4156](calls/41.md#s4156) | [00:11E5](rom.md#p0011E5) | `OP2ToOP1` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP2 into OP1, leaving OP2 intact. |
| [$4159](calls/41.md#s4159) | [00:11EB](rom.md#p0011EB) | `Mov11B` | WikiTI, Wilson | Return | Copy 11 consecutive bytes from the address in HL to the address in DE. |
| [$415C](calls/41.md#s415C) | [00:11ED](rom.md#p0011ED) | `Mov10B` | TI, TI SDK, Wilson | Return | Copy 10 consecutive bytes from the address in HL to the address in DE. |
| [$415F](calls/41.md#s415F) | [00:11EF](rom.md#p0011EF) | `Mov9B` | TI, TI SDK, Wilson | Return | Copy 9 consecutive bytes from the address in HL to the address in DE. |
| [$4162](calls/41.md#s4162) | [00:11EF](rom.md#p0011EF) | `mov9B2` | Wilson | Return | Copy 9 consecutive bytes from the address in HL to the address in DE. |
| [$4165](calls/41.md#s4165) | [00:11F1](rom.md#p0011F1) | `Mov8B` | TI, TI SDK, Wilson | Return | Copy 8 consecutive bytes from the address in HL to the address in DE. |
| [$4168](calls/41.md#s4168) | [00:11F3](rom.md#p0011F3) | `Mov7B` | TI, TI SDK, Wilson | Return | Copy 7 consecutive bytes from the address in HL to the address in DE. |
| [$416B](calls/41.md#s416B) | [00:11F3](rom.md#p0011F3) | `Mov7B2` | Wilson | Return | Copy 7 consecutive bytes from the address in HL to the address in DE. |
| [$416E](calls/41.md#s416E) | [00:1244](rom.md#p001244) | `OP2ToOP3` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP2 into OP3, leaving OP2 intact. |
| [$4171](calls/41.md#s4171) | [00:124C](rom.md#p00124C) | `OP4ToOP3` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP4 into OP3, leaving OP4 intact. |
| [$4174](calls/41.md#s4174) | [00:1251](rom.md#p001251) | `OP5ToOP3` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP5 into OP3, leaving OP5 intact. |
| [$4177](calls/41.md#s4177) | [00:1256](rom.md#p001256) | `OP4ToOP6` | TI, TI SDK, Wilson | Return | Copy all 11 bytes of OP4 into OP6, leaving OP4 intact. |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | `Mov9ToOP1` | TI, TI SDK, Wilson | Return | Copy a nine-byte number from HL to OP1. |
| [$417D](calls/41.md#s417D) | [00:1263](rom.md#p001263) | `Mov9OP1OP2` | TI, TI SDK, Wilson | Return | Load adjacent nine-byte numbers into OP1 and OP2. |
| [$4180](calls/41.md#s4180) | [00:1264](rom.md#p001264) | `Mov9ToOP2` | TI, TI SDK, Wilson | Return | Copy a nine-byte number from HL to OP2. |
| [$4183](calls/41.md#s4183) | [00:1269](rom.md#p001269) | `MovFrOP1` | TI, TI SDK, Wilson | Return | Copy the nine-byte value in OP1 to the address in DE. |
| [$4186](calls/41.md#s4186) | [00:126E](rom.md#p00126E) | `OP4Set1` | TI, TI SDK, Wilson | Return | Put the number 1 in OP4 in TI floating-point format. |
| [$4189](calls/41.md#s4189) | [00:1273](rom.md#p001273) | `OP3Set1` | TI, TI SDK, Wilson | Return | Put the number 1 in OP3 in TI floating-point format. |
| [$418C](calls/41.md#s418C) | [00:1278](rom.md#p001278) | `OP2Set8` | TI, TI SDK, Wilson | Return | Put the number 8 in OP2 in TI floating-point format. |
| [$418F](calls/41.md#s418F) | [00:127F](rom.md#p00127F) | `OP2Set5` | TI, TI SDK, Wilson | Return | Put the number 5 in OP2 in TI floating-point format. |
| [$4192](calls/41.md#s4192) | [00:1281](rom.md#p001281) | `OP2SetA` | TI, TI SDK, Wilson | Return | Convert the two packed decimal digits in A to a real in OP2. For example, $45 gives 4.5. |
| [$4195](calls/41.md#s4195) | [00:1286](rom.md#p001286) | `OP2Set4` | TI, TI SDK, Wilson | Return | Put the number 4 in OP2 in TI floating-point format. |
| [$4198](calls/41.md#s4198) | [00:128D](rom.md#p00128D) | `OP2Set3` | TI, TI SDK, Wilson | Return | Put the number 3 in OP2 in TI floating-point format. |
| [$419B](calls/41.md#s419B) | [00:1295](rom.md#p001295) | `OP1Set1` | TI, TI SDK, Wilson | Return | Put the number 1 in OP1 in TI floating-point format. |
| [$419E](calls/41.md#s419E) | [00:129A](rom.md#p00129A) | `OP1Set4` | TI, TI SDK, Wilson | Return | Put the number 4 in OP1 in TI floating-point format. |
| [$41A1](calls/41.md#s41A1) | [00:12A1](rom.md#p0012A1) | `OP1Set3` | TI, TI SDK, Wilson | Return | Put the number 3 in OP1 in TI floating-point format. |
| [$41A4](calls/41.md#s41A4) | [00:12A8](rom.md#p0012A8) | `OP3Set2` | TI, TI SDK, Wilson | Return | Put the number 2 in OP3 in TI floating-point format. |
| [$41A7](calls/41.md#s41A7) | [00:12AD](rom.md#p0012AD) | `OP1Set2` | TI, TI SDK, Wilson | Return | Put the number 2 in OP1 in TI floating-point format. |
| [$41AA](calls/41.md#s41AA) | [00:12B2](rom.md#p0012B2) | `OP2Set2` | TI, TI SDK, Wilson | Return | Put the number 2 in OP2 in TI floating-point format. |
| [$41AD](calls/41.md#s41AD) | [00:12BD](rom.md#p0012BD) | `OP2Set1` | TI, TI SDK, Wilson | Return | Put the number 1 in OP2 in TI floating-point format. |
| [$41B0](calls/41.md#s41B0) | [00:12CC](rom.md#p0012CC) | `Zero16D` | TI, TI SDK, Wilson | Return | Clear eight bytes at HL, enough for sixteen packed decimal digits. |
| [$41B3](calls/41.md#s41B3) | [00:12DD](rom.md#p0012DD) | `OP5Set0` | TI, TI SDK, Wilson | Return | Put the number 0 in OP5 in TI floating-point format. |
| [$41B6](calls/41.md#s41B6) | [00:12E2](rom.md#p0012E2) | `OP4Set0` | TI, TI SDK, Wilson | Return | Put the number 0 in OP4 in TI floating-point format. |
| [$41B9](calls/41.md#s41B9) | [00:12E7](rom.md#p0012E7) | `OP3Set0` | TI, TI SDK, Wilson | Return | Put the number 0 in OP3 in TI floating-point format. |
| [$41BC](calls/41.md#s41BC) | [00:12F3](rom.md#p0012F3) | `OP2Set0` | TI, TI SDK, Wilson | Return | Put the number 0 in OP2 in TI floating-point format. |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | `OP1Set0` | TI, TI SDK, Wilson | Return | Put the number 0 in OP1 in TI floating-point format. |
| [$41C2](calls/41.md#s41C2) | [00:12F9](rom.md#p0012F9) | `SetNum0` | WikiTI | Return | Write floating-point zero at HL. |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | `ZeroOP1` | TI, TI SDK, Wilson | Return | Clear all 11 bytes of OP1, including the two bytes beyond a stored real. |
| [$41C8](calls/41.md#s41C8) | [00:1306](rom.md#p001306) | `ZeroOP2` | TI, TI SDK, Wilson | Return | Clear all 11 bytes of OP2, including the two bytes beyond a stored real. |
| [$41CB](calls/41.md#s41CB) | [00:130B](rom.md#p00130B) | `ZeroOP3` | TI, TI SDK, Wilson | Return | Clear all 11 bytes of OP3, including the two bytes beyond a stored real. |
| [$41CE](calls/41.md#s41CE) | [00:130E](rom.md#p00130E) | `ZeroOP` | TI, TI SDK, Wilson | Return | Clear an eleven-byte operand register at HL. |
| [$41D1](calls/41.md#s41D1) | [00:1316](rom.md#p001316) | `ClrLp` | TI, TI SDK, Wilson | Return | Clear a counted block of bytes at HL. |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | `ShRAcc` | TI, WikiTI, Wilson | Return | Move the high four bits of A into its low half. |
| [$41D7](calls/41.md#s41D7) | [00:1325](rom.md#p001325) | `ShLAcc` | WikiTI, Wilson | Return | Shift the low four bits of A into its high half. |
| [$41DA](calls/41.md#s41DA) | [00:1333](rom.md#p001333) | `ShR18` | Wilson | Return | Shift an 18-digit packed decimal field right by one digit. |
| [$41DD](calls/41.md#s41DD) | [00:1334](rom.md#p001334) | `SHR18A` | Wilson | Return | Shift an 18-digit packed decimal field right using A for the incoming digit. |
| [$41E0](calls/41.md#s41E0) | [00:133C](rom.md#p00133C) | `SHR16` | Wilson | Return | Shift a 16-digit mantissa right one decimal place. |
| [$41E3](calls/41.md#s41E3) | [00:1340](rom.md#p001340) | `SHR14` | Wilson | Return | Shift a 14-digit mantissa right one decimal place. |
| [$41E6](calls/41.md#s41E6) | [00:1370](rom.md#p001370) | `SHL16` | Wilson | Return | Shift a 16-digit mantissa left one decimal place. |
| [$41E9](calls/41.md#s41E9) | [00:1374](rom.md#p001374) | `SHL14` | Wilson | Return | Shift a 14-digit mantissa left one decimal place. |
| [$41EC](calls/41.md#s41EC) | [00:1394](rom.md#p001394) | `SRDO1` | Wilson | Return | Shift OP1’s decimal digits right. |
| [$41EF](calls/41.md#s41EF) | [00:13A1](rom.md#p0013A1) | `SHRDRND` | Wilson | Return | Shift the decimal mantissa right on the rounding path. |
| [$41F2](calls/41.md#s41F2) | [00:13E1](rom.md#p0013E1) | `MANTPA` | Wilson | Return | Carry a decimal increment through the mantissa. |
| [$41F5](calls/41.md#s41F5) | [00:13E3](rom.md#p0013E3) | `ADDPROP` | Wilson | Return | Propagate carry across packed decimal digits. |
| [$41F8](calls/41.md#s41F8) | [00:13E4](rom.md#p0013E4) | `ADDPROPLP` | Wilson | Return | Continue propagating a decimal carry through more digits. |
| [$41FB](calls/41.md#s41FB) | [00:1427](rom.md#p001427) | `ADD16D` | Wilson | Return | Add two 16-digit packed decimal values. |
| [$41FE](calls/41.md#s41FE) | [00:142D](rom.md#p00142D) | `ADD14D` | Wilson | Return | Add two 14-digit packed decimal values. |

<a id="q42"></a>
## $42xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4201](calls/42.md#s4201) | [00:149C](rom.md#p00149C) | `SUB16D` | Wilson | Return | Subtract 16-digit packed decimal values. |
| [$4204](calls/42.md#s4204) | [00:14A2](rom.md#p0014A2) | `SUB14D` | Wilson | Return | Subtract 14-digit packed decimal values. |
| [$4207](calls/42.md#s4207) | [00:14E5](rom.md#p0014E5) | `OP2ExOP6` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP2 and OP6. |
| [$420A](calls/42.md#s420A) | [00:14EA](rom.md#p0014EA) | `OP5ExOP6` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP5 and OP6. |
| [$420D](calls/42.md#s420D) | [00:14F2](rom.md#p0014F2) | `OP1ExOP5` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP1 and OP5. |
| [$4210](calls/42.md#s4210) | [00:14F7](rom.md#p0014F7) | `OP1ExOP6` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP1 and OP6. |
| [$4213](calls/42.md#s4213) | [00:14FC](rom.md#p0014FC) | `OP2ExOP4` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP2 and OP4. |
| [$4216](calls/42.md#s4216) | [00:1501](rom.md#p001501) | `OP2ExOP5` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP2 and OP5. |
| [$4219](calls/42.md#s4219) | [00:1509](rom.md#p001509) | `OP1ExOP3` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP1 and OP3. |
| [$421C](calls/42.md#s421C) | [00:150E](rom.md#p00150E) | `OP1ExOP4` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP1 and OP4. |
| [$421F](calls/42.md#s421F) | [00:151C](rom.md#p00151C) | `OP1ExOP2` | TI, TI SDK, Wilson | Return | Exchange the full 11-byte contents of OP1 and OP2. |
| [$4222](calls/42.md#s4222) | [00:1524](rom.md#p001524) | `ExLp` | TI, TI SDK, Wilson | Return | Exchange the two counted memory ranges addressed by HL and DE. |
| [$4225](calls/42.md#s4225) | [00:152E](rom.md#p00152E) | `CkOP1C0` | TI, TI SDK, Wilson | Return | Test whether both components of a complex number are zero. |
| [$4228](calls/42.md#s4228) | [00:1533](rom.md#p001533) | `CkOP1FP0` | TI, TI SDK, Wilson | Return | Test OP1 for floating-point zero using its first mantissa byte. |
| [$422B](calls/42.md#s422B) | [00:1538](rom.md#p001538) | `CkOP2FP0` | TI, TI SDK, Wilson | Return | Test OP2 for floating-point zero using its first mantissa byte. |
| [$422E](calls/42.md#s422E) | [00:1541](rom.md#p001541) | `PosNo0Int` | TI, TI SDK, Wilson | Return | Test OP1 for a strictly positive integer. |
| [$4231](calls/42.md#s4231) | [00:1547](rom.md#p001547) | `CkPosInt` | TI, TI SDK | Return | Test OP1 for a nonnegative integer. |
| [$4234](calls/42.md#s4234) | [00:1550](rom.md#p001550) | `CkInt` | TI, TI SDK | Return | Check whether OP1 is an integer. |
| [$4237](calls/42.md#s4237) | [00:1554](rom.md#p001554) | `CkOdd` | TI, TI SDK | Return | Check the parity of the integer in OP1. |
| [$423A](calls/42.md#s423A) | [00:1589](rom.md#p001589) | `CKOP1M` | Wilson | Return | Compare the beginning of OP1’s mantissa with A and check the following digits. |
| [$423D](calls/42.md#s423D) | [00:1598](rom.md#p001598) | `GETCONOP1` | WikiTI, Wilson | Return | Load a numeric constant selected by A into OP1. |
| [$4240](calls/42.md#s4240) | [00:159D](rom.md#p00159D) | `GETCONOP2` | WikiTI, Wilson | Return | Load a numeric constant selected by A into OP2. |
| [$4243](calls/42.md#s4243) | [00:15B9](rom.md#p0015B9) | `PIDIV2` | Wilson | Data | Constant data for π/2, a quarter turn in radians. Use constant index 1 with GetConOP1 or GetConOP2. |
| [$4246](calls/42.md#s4246) | [00:15C2](rom.md#p0015C2) | `PIDIV4` | Wilson | Data | Constant data for π/4, half a right angle. Use constant index 2 with GetConOP1 or GetConOP2. |
| [$4249](calls/42.md#s4249) | [00:15EF](rom.md#p0015EF) | `TwoPiDigits` | Research | Data | Packed decimal digits of 2π, one full turn. These seven bytes contain only the mantissa. |
| [$424C](calls/42.md#s424C) | [00:15F6](rom.md#p0015F6) | `PiDigits` | Research | Data | Likely the packed decimal digits of π. The seven bytes have no sign or exponent and cannot be used as a complete TI Real. |
| [$424F](calls/42.md#s424F) | [00:160B](rom.md#p00160B) | `ExpToHex` | TI, TI SDK, Wilson | Return | Convert the biased decimal exponent at HL to an integer. |
| [$4252](calls/42.md#s4252) | [00:1615](rom.md#p001615) | `OP1ExpToDec` | TI, TI SDK, Wilson | Return | Convert OP1’s biased exponent for decimal display. |
| [$4255](calls/42.md#s4255) | [00:1632](rom.md#p001632) | `CkOP2Pos` | TI, TI SDK | Return | Test whether OP2’s sign bit is clear. |
| [$4258](calls/42.md#s4258) | [00:1637](rom.md#p001637) | `CkOP1Pos` | TI, TI SDK, Wilson | Return | Test whether OP1’s sign bit is clear. |
| [$425B](calls/42.md#s425B) | [00:163D](rom.md#p00163D) | `ClrOP2S` | TI, TI SDK, Wilson | Return | Clear OP2’s sign bit. |
| [$425E](calls/42.md#s425E) | [00:1642](rom.md#p001642) | `ClrOP1S` | TI, TI SDK, Wilson | Return | Take the absolute value of OP1 by clearing its sign bit. |
| [$4261](calls/42.md#s4261) | [00:1649](rom.md#p001649) | `FDiv100` | WikiTI | Return | Divide OP1 by 100. |
| [$4264](calls/42.md#s4264) | [00:164C](rom.md#p00164C) | `FDiv10` | WikiTI | Return | Divide OP1 by ten. |
| [$4267](calls/42.md#s4267) | [00:1657](rom.md#p001657) | `DecO1Exp` | TI, TI SDK, WikiTI, Wilson | Return | Lower OP1’s decimal exponent by one. |
| [$426A](calls/42.md#s426A) | [00:165F](rom.md#p00165F) | `IncO1Exp` | WikiTI | Return | Raise OP1’s decimal exponent by one. |
| [$426D](calls/42.md#s426D) | [00:1662](rom.md#p001662) | `INCEXP` | Wilson | Return | Increment the exponent byte at HL. |
| [$4270](calls/42.md#s4270) | [00:1667](rom.md#p001667) | `CkValidNum` | TI, TI SDK, Wilson | Return | Check the numeric operand before using it. |
| [$4273](calls/42.md#s4273) | [00:16A7](rom.md#p0016A7) | `GETEXP` | Wilson | Return | Compare OP1’s exponent with the encoding for a power of zero. |
| [$4276](calls/42.md#s4276) | [00:16B3](rom.md#p0016B3) | `HTimesL` | TI, TI SDK, Wilson | Return | Multiply the unsigned bytes H and L into HL. |
| [$4279](calls/42.md#s4279) | [00:16BF](rom.md#p0016BF) | `EOP1NotReal` | TI, TI SDK, Wilson | Return | Require a real operand in OP1. |
| [$427C](calls/42.md#s427C) | [00:16F5](rom.md#p0016F5) | `ThetaName` | TI, TI SDK, Wilson | Return | Put the variable name θ into OP1. |
| [$427F](calls/42.md#s427F) | [00:16F9](rom.md#p0016F9) | `RName` | TI, TI SDK, Wilson | Return | Put the variable name R into OP1. |
| [$4282](calls/42.md#s4282) | [00:16FD](rom.md#p0016FD) | `RegEqName` | WikiTI | Return | Build the RegEQ name in OP1. |
| [$4285](calls/42.md#s4285) | [00:1703](rom.md#p001703) | `nName` | WikiTI | Return | Build the name for n in OP1. |
| [$4288](calls/42.md#s4288) | [00:170E](rom.md#p00170E) | `XName` | TI, TI SDK, Wilson | Return | Put the variable name X into OP1. |
| [$428B](calls/42.md#s428B) | [00:1712](rom.md#p001712) | `YName` | TI, TI SDK, Wilson | Return | Put the variable name Y into OP1. |
| [$428E](calls/42.md#s428E) | [00:1716](rom.md#p001716) | `TName` | TI, TI SDK, Wilson | Return | Put the variable name T into OP1. |
| [$4291](calls/42.md#s4291) | [00:1718](rom.md#p001718) | `RealName` | WikiTI | Return | Build a real-variable name in OP1. |
| [$4294](calls/42.md#s4294) | [00:1721](rom.md#p001721) | `SETesTOfps` | Wilson | Return | Record the current Floating Point Stack pointer as the expression stack boundary. |
| [$4297](calls/42.md#s4297) | [00:1728](rom.md#p001728) | `MarkTempDirty` | WikiTI | Return | Mark a temporary object in the Symbol Table for cleanup. |
| [$429A](calls/42.md#s429A) | [00:176C](rom.md#p00176C) | `OP1MOP2EXP` | Wilson | Return | Subtract the exponent of OP2 from that of OP1. |
| [$429D](calls/42.md#s429D) | [00:1776](rom.md#p001776) | `OP1EXPMinusE` | Wilson | Return | Return the biased exponent byte of OP1 minus E in A. OP1 itself is unchanged. |
| [$42A0](calls/42.md#s42A0) | [00:178A](rom.md#p00178A) | `CHKERRBREAK` | Wilson | Return | Check whether the user requested a break. |
| [$42A3](calls/42.md#s42A3) | [00:179C](rom.md#p00179C) | `IsA2ByteTok` | TI, TI SDK, WikiTI | Return | Check whether A starts a two-byte calculator token. |
| [$42A6](calls/42.md#s42A6) | [00:17B4](rom.md#p0017B4) | `GETLASTENTRY` | Wilson | Return | Select an expression from the home screen’s entry history. |
| [$42A9](calls/42.md#s42A9) | [00:17CF](rom.md#p0017CF) | `GETLASTENTRYPTR` | Wilson | Return | Locate a numbered history entry by walking its length-prefixed records. |
| [$42AC](calls/42.md#s42AC) | [00:17E5](rom.md#p0017E5) | `REGCLRCHNG` | Wilson | Return | Clear the recorded change flags. |
| [$42AF](calls/42.md#s42AF) | [00:1866](rom.md#p001866) | `RESETWINTOP` | Wilson | Return | Reset the top row of the text window for the current display mode. |
| [$42B2](calls/42.md#s42B2) | [00:187F](rom.md#p00187F) | `LCDSetYAutoInc` | WikiTI | Return | Select automatic Y increment on the LCD controller. |
| [$42B5](calls/42.md#s42B5) | [00:1889](rom.md#p001889) | `LCDSetXAutoInc` | WikiTI | Return | Select automatic X increment on the LCD controller. |
| [$42B8](calls/42.md#s42B8) | [00:188E](rom.md#p00188E) | `ISO1NONTLSTorPROG` | Wilson | Return | Test OP1 for a named list or program. |
| [$42BB](calls/42.md#s42BB) | [00:1896](rom.md#p001896) | `ISO1NONTEMPLST` | Wilson | Return | Check the name prefix used for a nontemporary list. |
| [$42BE](calls/42.md#s42BE) | [00:189C](rom.md#p00189C) | `IS_A_LSTorCLST` | Wilson | Return | Test A for a real or complex list type. |
| [$42C1](calls/42.md#s42C1) | [00:18A2](rom.md#p0018A2) | `CHK_HL_999` | Wilson | Return | Check the 999-element limit and available memory. |
| [$42C4](calls/42.md#s42C4) | [00:18C3](rom.md#p0018C3) | `Equ_or_NewEqu` | TI, TI SDK | Return | Recognize the two equation object types. |
| [$42C7](calls/42.md#s42C7) | [00:18DF](rom.md#p0018DF) | `ErrD_OP1NotPos` | TI, TI SDK | Return | Check the sign of OP1 and signal a domain error for a rejected value. |
| [$42CA](calls/42.md#s42CA) | [00:18E6](rom.md#p0018E6) | `ErrD_OP1Not_R` | TI, TI SDK, Wilson | Return | Require a real operand for a domain check. |
| [$42CD](calls/42.md#s42CD) | [00:18EB](rom.md#p0018EB) | `ErrD_OP1NotPosInt` | TI, TI SDK, Wilson | Return | Require a positive integer for the operation. |
| [$42D0](calls/42.md#s42D0) | [00:18F0](rom.md#p0018F0) | `ErrD_OP1_LE_0` | TI, TI SDK, Wilson | Return | Reject zero and negative values with a domain error. |
| [$42D3](calls/42.md#s42D3) | [00:18F3](rom.md#p0018F3) | `ErrD_OP1_0` | TI, TI SDK, Wilson | Return | Reject zero with a domain error. |
| [$42D6](calls/42.md#s42D6) | [00:18F9](rom.md#p0018F9) | `FINDSYM_GET_SIZE` | Wilson | Return | Look up the named variable and determine its data size. |
| [$42D9](calls/42.md#s42D9) | [00:1903](rom.md#p001903) | `STO_STATVAR` | Wilson | Return | Store OP1 in the statistics result selected by A. |
| [$42DC](calls/42.md#s42DC) | [00:190F](rom.md#p00190F) | `Rcl_StatVar` | TI, TI SDK, Wilson | Return | Recall the selected statistics result into OP1. |
| [$42DF](calls/42.md#s42DF) | [00:1914](rom.md#p001914) | `CkOP2Real` | TI, TI SDK, Wilson | Return | Test the Real type tag in OP2. |
| [$42E2](calls/42.md#s42E2) | [00:1928](rom.md#p001928) | `GET_X_INDIRECT` | Wilson | Return | Use a list of indices to select an X value indirectly. |
| [$42E5](calls/42.md#s42E5) | [00:1A1C](rom.md#p001A1C) | `MemChk` | TI, TI SDK, WikiTI, Wilson | Return | Calculate free RAM between the Floating Point Stack and the Operator Stack. |
| [$42E8](calls/42.md#s42E8) | [00:1A2E](rom.md#p001A2E) | `CMPPRGNAMLEN1` | Wilson | Return | Measure the length of a program name. |
| [$42EB](calls/42.md#s42EB) | [00:1A31](rom.md#p001A31) | `CMPPRGNAMLEN` | Wilson | Return | Count characters in a program name. |
| [$42EE](calls/42.md#s42EE) | [00:1A53](rom.md#p001A53) | `FINDPROGSYM` | Wilson | Return | Look up a program in the Symbol Table. |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | `ChkFindSym` | TI, TI SDK, WikiTI, Wilson | Return | Look up the name in OP1 and signal a missing entry with carry. |
| [$42F4](calls/42.md#s42F4) | [00:1A5E](rom.md#p001A5E) | `FindSym` | TI, TI SDK, WikiTI, Wilson | Return | Find the Symbol Table entry and data location of a named object. |
| [$42F7](calls/42.md#s42F7) | [00:1B7A](rom.md#p001B7A) | `InsertMem` | TI, TI SDK, WikiTI, Wilson | Return | Make room in RAM by moving the data at and above DE and updating pointers. |
| [$42FA](calls/42.md#s42FA) | [00:1B84](rom.md#p001B84) | `InsertMemNoUpdateVAT` | WikiTI | Return | Open a gap in RAM without updating the Symbol Table. |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | `EnoughMem` | TI, TI SDK, WikiTI, Wilson | Return | Check whether the requested RAM allocation fits. |

<a id="q43"></a>
## $43xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4300](calls/43.md#s4300) | [00:1BFC](rom.md#p001BFC) | `CMPMEMNEED` | Wilson | Return | Compare available RAM with the space required by the object. |
| [$4303](calls/43.md#s4303) | [00:1C06](rom.md#p001C06) | `CREATEPVAR4` | Wilson | Return | Allocate a program with a variable-length name. |
| [$4306](calls/43.md#s4306) | [00:1C33](rom.md#p001C33) | `CREATEPVAR3` | Wilson | Return | Complete program allocation using a name length on the caller’s stack. |
| [$4309](calls/43.md#s4309) | [00:1C6B](rom.md#p001C6B) | `CREATEVAR3` | Wilson | Return | Allocate data and a Symbol Table entry for a fixed-length name. |
| [$430C](calls/43.md#s430C) | [00:1C99](rom.md#p001C99) | `CreateCplx` | TI, TI SDK, WikiTI, Wilson | Return | Create a complex variable. |
| [$430F](calls/43.md#s430F) | [00:1CA1](rom.md#p001CA1) | `CreateReal` | TI, TI SDK, WikiTI, Wilson | Return | Create a real variable with nine bytes of data. |
| [$4312](calls/43.md#s4312) | [00:1CA8](rom.md#p001CA8) | `CreateTempRList` | WikiTI, Wilson | Return | Allocate a temporary real list. |
| [$4315](calls/43.md#s4315) | [00:1CAE](rom.md#p001CAE) | `CreateRList` | TI, TI SDK, WikiTI, Wilson | Return | Create a named real list. |
| [$4318](calls/43.md#s4318) | [00:1CD7](rom.md#p001CD7) | `CreateTempCList` | WikiTI | Return | Allocate a temporary complex list with HL elements. DE points to the two-byte count and OP1 holds the list descriptor. |
| [$431B](calls/43.md#s431B) | [00:1CDD](rom.md#p001CDD) | `CreateCList` | TI, TI SDK, WikiTI, Wilson | Return | Create a named complex list. |
| [$431E](calls/43.md#s431E) | [00:1CE3](rom.md#p001CE3) | `CreateTempRMat` | WikiTI | Return | Allocate a temporary real matrix with the dimensions packed in HL. DE points to the two dimension bytes and OP1 holds the matrix descriptor. |
| [$4321](calls/43.md#s4321) | [00:1CE9](rom.md#p001CE9) | `CreateRMat` | TI, TI SDK, WikiTI, Wilson | Return | Create a real matrix with the requested dimensions. |
| [$4324](calls/43.md#s4324) | [00:1CF1](rom.md#p001CF1) | `CreateTempString` | WikiTI, Wilson | Return | Allocate a temporary string of HL bytes. DE points to its length word and OP1 holds the string descriptor. |
| [$4327](calls/43.md#s4327) | [00:1CF7](rom.md#p001CF7) | `CreateStrng` | TI, TI SDK, Wilson | Return | Create a named string. |
| [$432A](calls/43.md#s432A) | [00:1D05](rom.md#p001D05) | `Create0Equ` | TI, TI SDK, WikiTI, Wilson | Return | Create an empty equation. |
| [$432D](calls/43.md#s432D) | [00:1D0A](rom.md#p001D0A) | `CreateTempEqu` | WikiTI, Wilson | Return | Allocate a temporary equation. |
| [$4330](calls/43.md#s4330) | [00:1D10](rom.md#p001D10) | `CreateEqu` | TI, TI SDK, WikiTI, Wilson | Return | Create a named equation. |
| [$4333](calls/43.md#s4333) | [00:1D14](rom.md#p001D14) | `CreatePict` | TI, TI SDK, WikiTI, Wilson | Return | Create a picture variable. |
| [$4336](calls/43.md#s4336) | [00:1D1B](rom.md#p001D1B) | `CreateGDB` | WikiTI, Wilson | Return | Create a graph database variable. |
| [$4339](calls/43.md#s4339) | [00:1D27](rom.md#p001D27) | `CreateProg` | TI, TI SDK, WikiTI, Wilson | Return | Create a program. |
| [$433C](calls/43.md#s433C) | [00:1D5B](rom.md#p001D5B) | `CHKDEL` | Wilson | Return | Check an existing variable before replacing it. |
| [$433F](calls/43.md#s433F) | [00:1D64](rom.md#p001D64) | `CHKDELA` | Wilson | Return | Check whether the existing object’s storage can be reused. |
| [$4342](calls/43.md#s4342) | [00:1D9F](rom.md#p001D9F) | `ADJPARSER` | Wilson | Return | Relocate the three parser addresses after moving RAM. |
| [$4345](calls/43.md#s4345) | [00:1DC0](rom.md#p001DC0) | `AdjMath` | WikiTI | Return | Adjust the math workspace pointers affected by a memory move. |
| [$4348](calls/43.md#s4348) | [00:1E15](rom.md#p001E15) | `ADJM7` | Wilson | Return | Adjust the shorter group of workspace pointers. |
| [$434B](calls/43.md#s434B) | [00:1F46](rom.md#p001F46) | `DELMEMA` | Wilson | Return | Close a gap by shifting the following data toward lower addresses. |
| [$434E](calls/43.md#s434E) | [00:1F5C](rom.md#p001F5C) | `GET_FORM_NUM` | Wilson | Return | Read the name length from a Symbol Table entry. |
| [$4351](calls/43.md#s4351) | [00:1FC0](rom.md#p001FC0) | `DelVar` | TI, TI SDK, WikiTI, Wilson | Return | Delete a variable and reclaim its storage. |
| [$4354](calls/43.md#s4354) | [00:1FC7](rom.md#p001FC7) | `DELVARIO` | Wilson | Return | Delete a variable during a link transfer. |
| [$4357](calls/43.md#s4357) | [00:2020](rom.md#p002020) | `DelMem` | TI, TI SDK, WikiTI, Wilson | Return | Remove a range of RAM and move subsequent data down. |
| [$435A](calls/43.md#s435A) | [00:2023](rom.md#p002023) | `DELVAR3D` | Wilson | Return | Lower allocation boundaries and adjust affected pointers. |
| [$435D](calls/43.md#s435D) | [00:2028](rom.md#p002028) | `DELVAR3C` | Wilson | Return | Lower the allocation boundaries. The data pointer stayed in place in the test. |
| [$4360](calls/43.md#s4360) | [00:2050](rom.md#p002050) | `DelVar3DC` | WikiTI | Return | Raise the allocation boundaries. No data moved in the tested case. |
| [$4363](calls/43.md#s4363) | [00:20A8](rom.md#p0020A8) | `IsFixedName` | WikiTI | Return | Check whether a variable uses a fixed-size name. |
| [$4366](calls/43.md#s4366) | [00:20CA](rom.md#p0020CA) | `DelVarEntry` | WikiTI | Return | Remove a Symbol Table entry and adjust affected pointers. |
| [$4369](calls/43.md#s4369) | [00:215A](rom.md#p00215A) | `DataSizeA` | TI, TI SDK, Wilson | Return | Calculate an object’s data size using the size argument in BC. |
| [$436C](calls/43.md#s436C) | [00:2172](rom.md#p002172) | `DataSize` | TI, TI SDK, Wilson | Return | Calculate an object’s data size using the object at HL. |
| [$436F](calls/43.md#s436F) | [00:21B1](rom.md#p0021B1) | `PopMCplxO1` | TI, TI SDK | Return | Pop a complex number into OP1 and OP2. |
| [$4372](calls/43.md#s4372) | [00:21B4](rom.md#p0021B4) | `POPMCPLX` | Wilson | Return | Pop a complex number into two operand slots starting at DE. |
| [$4375](calls/43.md#s4375) | [00:21B7](rom.md#p0021B7) | `MOVCPLX` | Wilson | Return | Copy a complex number into two operand slots starting at DE. |
| [$4378](calls/43.md#s4378) | [00:21BF](rom.md#p0021BF) | `PopOP5` | TI, TI SDK | Return | Take the top real value off the Floating Point Stack and put it in OP5. |
| [$437B](calls/43.md#s437B) | [00:21CF](rom.md#p0021CF) | `PopOP3` | TI, TI SDK | Return | Take the top real value off the Floating Point Stack and put it in OP3. |
| [$437E](calls/43.md#s437E) | [00:21DF](rom.md#p0021DF) | `PopOP1` | TI, TI SDK | Return | Take the top real value off the Floating Point Stack and put it in OP1. |
| [$4381](calls/43.md#s4381) | [00:21EB](rom.md#p0021EB) | `PopRealO6` | TI, TI SDK, Wilson | Return | Take the top real value off the Floating Point Stack and put it in OP6. |
| [$4384](calls/43.md#s4384) | [00:21F0](rom.md#p0021F0) | `PopRealO5` | TI, TI SDK, Wilson | Return | Take the top real value off the Floating Point Stack and put it in OP5. |
| [$4387](calls/43.md#s4387) | [00:21F5](rom.md#p0021F5) | `PopRealO4` | TI, TI SDK, Wilson | Return | Take the top real value off the Floating Point Stack and put it in OP4. |
| [$438A](calls/43.md#s438A) | [00:21FA](rom.md#p0021FA) | `PopRealO3` | TI, TI SDK, Wilson | Return | Take the top real value off the Floating Point Stack and put it in OP3. |
| [$438D](calls/43.md#s438D) | [00:21FF](rom.md#p0021FF) | `PopRealO2` | TI, TI SDK, Wilson | Return | Take the top real value off the Floating Point Stack and put it in OP2. |
| [$4390](calls/43.md#s4390) | [00:2204](rom.md#p002204) | `PopRealO1` | TI, TI SDK, WikiTI, Wilson | Return | Take the top real value off the Floating Point Stack and put it in OP1. |
| [$4393](calls/43.md#s4393) | [00:2207](rom.md#p002207) | `PopReal` | TI, TI SDK, Wilson | Return | Pop nine bytes from the Floating Point Stack to DE. |
| [$4396](calls/43.md#s4396) | [00:220D](rom.md#p00220D) | `FPOPCPLX` | Wilson | Return | Discard the top two stack entries used for a complex number. |
| [$4399](calls/43.md#s4399) | [00:2210](rom.md#p002210) | `FPOPREAL` | Wilson | Return | Discard the top nine-byte stack entry. |
| [$439C](calls/43.md#s439C) | [00:2213](rom.md#p002213) | `FPOPFPS` | Wilson | Return | Lower the Floating Point Stack pointer by BC bytes. |
| [$439F](calls/43.md#s439F) | [00:221B](rom.md#p00221B) | `DeallocFPS` | TI, TI SDK, Wilson | Return | Discard a count of nine-byte entries from the Floating Point Stack. |
| [$43A2](calls/43.md#s43A2) | [00:221F](rom.md#p00221F) | `DeallocFPS1` | TI, TI SDK, Wilson | Return | Lower the stack pointer by DE bytes, making the space reusable. |
| [$43A5](calls/43.md#s43A5) | [00:2229](rom.md#p002229) | `AllocFPS` | TI, TI SDK, Wilson | Return | Reserve a count of nine-byte entries on the Floating Point Stack. |
| [$43A8](calls/43.md#s43A8) | [00:222C](rom.md#p00222C) | `AllocFPS1` | TI, TI SDK, Wilson | Return | Reserve DE bytes on the Floating Point Stack. |
| [$43AB](calls/43.md#s43AB) | [00:2235](rom.md#p002235) | `PushRealO6` | TI, TI SDK, Wilson | Return | Push the real value in OP6 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43AE](calls/43.md#s43AE) | [00:223A](rom.md#p00223A) | `PushRealO5` | TI, TI SDK, Wilson | Return | Push the real value in OP5 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43B1](calls/43.md#s43B1) | [00:223F](rom.md#p00223F) | `PushRealO4` | TI, TI SDK, Wilson | Return | Push the real value in OP4 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43B4](calls/43.md#s43B4) | [00:2244](rom.md#p002244) | `PushRealO3` | TI, TI SDK, Wilson | Return | Push the real value in OP3 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43B7](calls/43.md#s43B7) | [00:2249](rom.md#p002249) | `PushRealO2` | TI, TI SDK, Wilson | Return | Push the real value in OP2 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43BA](calls/43.md#s43BA) | [00:224E](rom.md#p00224E) | `PushRealO1` | TI, TI SDK, WikiTI, Wilson | Return | Push the real value in OP1 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43BD](calls/43.md#s43BD) | [00:2251](rom.md#p002251) | `PushReal` | TI, TI SDK, Wilson | Return | Push the nine bytes at HL onto the Floating Point Stack. |
| [$43C0](calls/43.md#s43C0) | [00:2265](rom.md#p002265) | `PushOP5` | TI, TI SDK, Wilson | Return | Push the real value in OP5 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43C3](calls/43.md#s43C3) | [00:2273](rom.md#p002273) | `PushOP3` | TI, TI SDK, Wilson | Return | Push the real value in OP3 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43C6](calls/43.md#s43C6) | [00:2286](rom.md#p002286) | `PushMCplxO3` | TI, TI SDK | Return | Push the two components in OP3 and OP4 onto the Floating Point Stack. |
| [$43C9](calls/43.md#s43C9) | [00:228B](rom.md#p00228B) | `PushOP1` | TI, TI SDK, Wilson | Return | Push the real value in OP1 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43CC](calls/43.md#s43CC) | [00:2295](rom.md#p002295) | `PushMCplxO1` | TI, TI SDK | Return | Push the complex value in OP1 and OP2 onto the Floating Point Stack. |
| [$43CF](calls/43.md#s43CF) | [00:2298](rom.md#p002298) | `PushMCplx` | WikiTI | Return | Push two nine-byte components from eleven-byte slots starting at HL. |
| [$43D2](calls/43.md#s43D2) | [00:22AB](rom.md#p0022AB) | `ExMCplxO1` | Wilson | Return | Exchange the complex operand with the top two stack entries. |
| [$43D5](calls/43.md#s43D5) | [00:22BC](rom.md#p0022BC) | `Exch9` | TI, TI SDK, Wilson | Return | Exchange two nine-byte values. |
| [$43D8](calls/43.md#s43D8) | [00:22C1](rom.md#p0022C1) | `CpyTo1FPS11` | TI, TI SDK, Wilson | Return | Copy the twelfth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43DB](calls/43.md#s43DB) | [00:22CC](rom.md#p0022CC) | `CpyTo2FPS5` | TI, TI SDK, Wilson | Return | Copy the sixth entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$43DE](calls/43.md#s43DE) | [00:22D1](rom.md#p0022D1) | `CpyTo1FPS5` | TI, TI SDK, Wilson | Return | Copy the sixth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43E1](calls/43.md#s43E1) | [00:22DC](rom.md#p0022DC) | `CpyTo2FPS6` | TI, TI SDK, Wilson | Return | Copy the seventh entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$43E4](calls/43.md#s43E4) | [00:22E1](rom.md#p0022E1) | `CpyTo1FPS6` | TI, TI SDK, Wilson | Return | Copy the seventh entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43E7](calls/43.md#s43E7) | [00:22EB](rom.md#p0022EB) | `CpyTo2FPS7` | TI, TI SDK, Wilson | Return | Copy the eighth entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$43EA](calls/43.md#s43EA) | [00:22F0](rom.md#p0022F0) | `CpyTo1FPS7` | TI, TI SDK, Wilson | Return | Copy the eighth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43ED](calls/43.md#s43ED) | [00:22FA](rom.md#p0022FA) | `CpyTo1FPS8` | TI, TI SDK, Wilson | Return | Copy the ninth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43F0](calls/43.md#s43F0) | [00:22FF](rom.md#p0022FF) | `CpyTo2FPS8` | TI, TI SDK, Wilson | Return | Copy the ninth entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$43F3](calls/43.md#s43F3) | [00:2309](rom.md#p002309) | `CpyTo1FPS10` | TI, TI SDK, Wilson | Return | Copy the eleventh entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43F6](calls/43.md#s43F6) | [00:2313](rom.md#p002313) | `CpyTo1FPS9` | TI, TI SDK, Wilson | Return | Copy the tenth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$43F9](calls/43.md#s43F9) | [00:231D](rom.md#p00231D) | `CpyTo2FPS4` | TI, TI SDK, Wilson | Return | Copy the fifth entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$43FC](calls/43.md#s43FC) | [00:2327](rom.md#p002327) | `CpyTo6FPS3` | TI, TI SDK, Wilson | Return | Copy the fourth entry from the top of the Floating Point Stack into OP6 without popping it. |
| [$43FF](calls/43.md#s43FF) | [00:232C](rom.md#p00232C) | `CpyTo6FPS2` | TI, TI SDK, Wilson | Return | Copy the third entry from the top of the Floating Point Stack into OP6 without popping it. |

<a id="q44"></a>
## $44xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4402](calls/44.md#s4402) | [00:2331](rom.md#p002331) | `CpyTo2FPS3` | TI, TI SDK, Wilson | Return | Copy the fourth entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$4405](calls/44.md#s4405) | [00:2336](rom.md#p002336) | `CPYCTO1FPS3` | Wilson | Return | Copy the two nine-byte stack entries starting at FPS3 into the OP1 and OP2 pair. |
| [$4408](calls/44.md#s4408) | [00:2339](rom.md#p002339) | `CpyTo1FPS3` | TI, TI SDK, Wilson | Return | Copy the fourth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$440B](calls/44.md#s440B) | [00:233C](rom.md#p00233C) | `CPYFPS3` | Wilson | Return | Copy the fourth nine-byte entry from the top of the Floating Point Stack to DE. |
| [$440E](calls/44.md#s440E) | [00:2343](rom.md#p002343) | `CpyTo1FPS4` | TI, TI SDK, Wilson | Return | Copy the fifth entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$4411](calls/44.md#s4411) | [00:2348](rom.md#p002348) | `CpyTo3FPS2` | TI, TI SDK, Wilson | Return | Copy the third entry from the top of the Floating Point Stack into OP3 without popping it. |
| [$4414](calls/44.md#s4414) | [00:234D](rom.md#p00234D) | `CpyTo5FPST` | TI, TI SDK, Wilson | Return | Copy the top entry on the Floating Point Stack into OP5 without popping it. |
| [$4417](calls/44.md#s4417) | [00:2352](rom.md#p002352) | `CpyTo6FPST` | TI, TI SDK, Wilson | Return | Copy the top entry on the Floating Point Stack into OP6 without popping it. |
| [$441A](calls/44.md#s441A) | [00:2357](rom.md#p002357) | `CpyTo4FPST` | TI, TI SDK, Wilson | Return | Copy the top entry on the Floating Point Stack into OP4 without popping it. |
| [$441D](calls/44.md#s441D) | [00:235C](rom.md#p00235C) | `CpyTo3FPST` | TI, TI SDK, Wilson | Return | Copy the top entry on the Floating Point Stack into OP3 without popping it. |
| [$4420](calls/44.md#s4420) | [00:2361](rom.md#p002361) | `CpyTo2FPST` | TI, TI SDK, Wilson | Return | Copy the top entry on the Floating Point Stack into OP2 without popping it. |
| [$4423](calls/44.md#s4423) | [00:2366](rom.md#p002366) | `CpyTo1FPST` | TI, TI SDK, Wilson | Return | Copy the top entry on the Floating Point Stack into OP1 without popping it. |
| [$4426](calls/44.md#s4426) | [00:2369](rom.md#p002369) | `CPYFPST` | Wilson | Return | Copy the top nine-byte stack entry to DE without popping it. |
| [$4429](calls/44.md#s4429) | [00:236E](rom.md#p00236E) | `CpyStack` | TI, TI SDK, Wilson | Return | Copy the nine bytes immediately below the supplied stack address to DE. |
| [$442C](calls/44.md#s442C) | [00:2375](rom.md#p002375) | `CpyTo3FPS1` | TI, TI SDK, Wilson | Return | Copy the second entry from the top of the Floating Point Stack into OP3 without popping it. |
| [$442F](calls/44.md#s442F) | [00:237A](rom.md#p00237A) | `CpyTo2FPS1` | TI, TI SDK, Wilson | Return | Copy the second entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$4432](calls/44.md#s4432) | [00:237F](rom.md#p00237F) | `CpyTo1FPS1` | TI, TI SDK, Wilson | Return | Copy the second entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$4435](calls/44.md#s4435) | [00:2382](rom.md#p002382) | `CPYFPS1` | Wilson | Return | Copy the second stack entry from the top to DE. |
| [$4438](calls/44.md#s4438) | [00:2389](rom.md#p002389) | `CpyTo2FPS2` | TI, TI SDK, Wilson | Return | Copy the third entry from the top of the Floating Point Stack into OP2 without popping it. |
| [$443B](calls/44.md#s443B) | [00:238E](rom.md#p00238E) | `CpyTo1FPS2` | TI, TI SDK, Wilson | Return | Copy the third entry from the top of the Floating Point Stack into OP1 without popping it. |
| [$443E](calls/44.md#s443E) | [00:2391](rom.md#p002391) | `CPYFPS2` | Wilson | Return | Copy the third stack entry from the top to DE. |
| [$4441](calls/44.md#s4441) | [00:2398](rom.md#p002398) | `CpyO3ToFPST` | TI, TI SDK, Wilson | Return | Replace the top entry on the Floating Point Stack with the nine bytes in OP3. The stack pointer stays in place. |
| [$4444](calls/44.md#s4444) | [00:239D](rom.md#p00239D) | `CpyO2ToFPST` | TI, TI SDK, Wilson | Return | Replace the top entry on the Floating Point Stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4447](calls/44.md#s4447) | [00:23A2](rom.md#p0023A2) | `CpyO6ToFPST` | TI, TI SDK, Wilson | Return | Replace the top entry on the Floating Point Stack with the nine bytes in OP6. The stack pointer stays in place. |
| [$444A](calls/44.md#s444A) | [00:23A7](rom.md#p0023A7) | `CpyO1ToFPST` | TI, TI SDK, Wilson | Return | Replace the top entry on the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$444D](calls/44.md#s444D) | [00:23AA](rom.md#p0023AA) | `CpyToFPST` | TI, TI SDK, Wilson | Return | Replace the top stack entry with nine bytes from DE. |
| [$4450](calls/44.md#s4450) | [00:23AF](rom.md#p0023AF) | `CpyToStack` | TI, TI SDK, Wilson | Return | Write nine bytes from DE into the slot below the supplied stack address. |
| [$4453](calls/44.md#s4453) | [00:23B7](rom.md#p0023B7) | `CpyO3ToFPS1` | TI, TI SDK, Wilson | Return | Replace the second entry from the top of the Floating Point Stack with the nine bytes in OP3. The stack pointer stays in place. |
| [$4456](calls/44.md#s4456) | [00:23BC](rom.md#p0023BC) | `CpyO5ToFPS1` | TI, TI SDK, Wilson | Return | Replace the second entry from the top of the Floating Point Stack with the nine bytes in OP5. The stack pointer stays in place. |
| [$4459](calls/44.md#s4459) | [00:23C1](rom.md#p0023C1) | `CpyO2ToFPS1` | TI, TI SDK, Wilson | Return | Replace the second entry from the top of the Floating Point Stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$445C](calls/44.md#s445C) | [00:23C6](rom.md#p0023C6) | `CpyO1ToFPS1` | TI, TI SDK, Wilson | Return | Replace the second entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$445F](calls/44.md#s445F) | [00:23C9](rom.md#p0023C9) | `CpyToFPS1` | TI, TI SDK, Wilson | Return | Replace the second stack entry from the top with the number at DE. |
| [$4462](calls/44.md#s4462) | [00:23D0](rom.md#p0023D0) | `CpyO2ToFPS2` | TI, TI SDK, Wilson | Return | Replace the third entry from the top of the Floating Point Stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4465](calls/44.md#s4465) | [00:23D5](rom.md#p0023D5) | `CpyO3ToFPS2` | TI, TI SDK, Wilson | Return | Replace the third entry from the top of the Floating Point Stack with the nine bytes in OP3. The stack pointer stays in place. |
| [$4468](calls/44.md#s4468) | [00:23DA](rom.md#p0023DA) | `CpyO6ToFPS2` | TI, TI SDK, Wilson | Return | Replace the third entry from the top of the Floating Point Stack with the nine bytes in OP6. The stack pointer stays in place. |
| [$446B](calls/44.md#s446B) | [00:23DF](rom.md#p0023DF) | `CpyO1ToFPS2` | TI, TI SDK, Wilson | Return | Replace the third entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$446E](calls/44.md#s446E) | [00:23E2](rom.md#p0023E2) | `CpyToFPS2` | TI, TI SDK, Wilson | Return | Replace the third stack entry from the top with the number at DE. |
| [$4471](calls/44.md#s4471) | [00:23E9](rom.md#p0023E9) | `CpyO5ToFPS3` | TI, TI SDK, Wilson | Return | Replace the fourth entry from the top of the Floating Point Stack with the nine bytes in OP5. The stack pointer stays in place. |
| [$4474](calls/44.md#s4474) | [00:23EE](rom.md#p0023EE) | `CpyO2ToFPS3` | TI, TI SDK, Wilson | Return | Replace the fourth entry from the top of the Floating Point Stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4477](calls/44.md#s4477) | [00:23F3](rom.md#p0023F3) | `CpyO1ToFPS3` | TI, TI SDK, Wilson | Return | Replace the fourth entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$447A](calls/44.md#s447A) | [00:23F6](rom.md#p0023F6) | `CpyToFPS3` | TI, TI SDK, Wilson | Return | Replace the fourth stack entry from the top with the number at DE. |
| [$447D](calls/44.md#s447D) | [00:23FD](rom.md#p0023FD) | `CpyO1ToFPS6` | TI, TI SDK, Wilson | Return | Replace the seventh entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4480](calls/44.md#s4480) | [00:2404](rom.md#p002404) | `CpyO1ToFPS7` | TI, TI SDK, Wilson | Return | Replace the eighth entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4483](calls/44.md#s4483) | [00:240E](rom.md#p00240E) | `CpyO1ToFPS5` | TI, TI SDK, Wilson | Return | Replace the sixth entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4486](calls/44.md#s4486) | [00:2418](rom.md#p002418) | `CpyO2ToFPS4` | TI, TI SDK, Wilson | Return | Replace the fifth entry from the top of the Floating Point Stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4489](calls/44.md#s4489) | [00:241D](rom.md#p00241D) | `CpyO1ToFPS4` | TI, TI SDK, Wilson | Return | Replace the fifth entry from the top of the Floating Point Stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$448C](calls/44.md#s448C) | [00:2427](rom.md#p002427) | `ErrNotEnoughMem` | TI, TI SDK, Wilson | Return | Signal that the requested allocation does not fit in memory. |
| [$448F](calls/44.md#s448F) | [00:2436](rom.md#p002436) | `FPSMINUS9` | Wilson | Return | Locate the top nine-byte Floating Point Stack entry. |
| [$4492](calls/44.md#s4492) | [00:2439](rom.md#p002439) | `HLMinus9` | WikiTI | Return | Move HL back one nine-byte entry. |
| [$4495](calls/44.md#s4495) | [00:2527](rom.md#p002527) | `ErrOverflow` | TI, TI SDK, Wilson | Error handler | Report a numeric overflow and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$4498](calls/44.md#s4498) | [00:252B](rom.md#p00252B) | `ErrDivBy0` | TI, TI SDK, Wilson | Error handler | Report division by zero and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$449B](calls/44.md#s449B) | [00:252F](rom.md#p00252F) | `ErrSingularMat` | TI, TI SDK, Wilson | Error handler | Report a singular matrix and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$449E](calls/44.md#s449E) | [00:2533](rom.md#p002533) | `ErrDomain` | TI, TI SDK, Wilson | Error handler | Report an argument outside the function’s domain and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44A1](calls/44.md#s44A1) | [00:2537](rom.md#p002537) | `ErrIncrement` | TI, TI SDK, Wilson | Error handler | Report an invalid increment and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44A4](calls/44.md#s44A4) | [00:253B](rom.md#p00253B) | `ErrNon_Real` | TI, TI SDK, Wilson | Error handler | Report a nonreal result in Real mode and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44A7](calls/44.md#s44A7) | [00:253F](rom.md#p00253F) | `ErrSyntax` | TI, TI SDK, Wilson | Error handler | Report a syntax error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44AA](calls/44.md#s44AA) | [00:2547](rom.md#p002547) | `ErrDataType` | TI, TI SDK, Wilson | Error handler | Report an incorrect data type and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44AD](calls/44.md#s44AD) | [00:254F](rom.md#p00254F) | `ErrArgument` | TI, TI SDK, Wilson | Error handler | Report an argument error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B0](calls/44.md#s44B0) | [00:2553](rom.md#p002553) | `ErrDimMismatch` | TI, TI SDK, Wilson | Error handler | Report incompatible dimensions and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B3](calls/44.md#s44B3) | [00:2557](rom.md#p002557) | `ErrDimension` | TI, TI SDK, Wilson | Error handler | Report an invalid dimension and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B6](calls/44.md#s44B6) | [00:255B](rom.md#p00255B) | `ErrUndefined` | TI, TI SDK, Wilson | Error handler | Report an undefined variable and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B9](calls/44.md#s44B9) | [00:255F](rom.md#p00255F) | `ErrMemory` | TI, TI SDK, Wilson | Error handler | Report insufficient memory and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44BC](calls/44.md#s44BC) | [00:2567](rom.md#p002567) | `ErrInvalid` | TI, TI SDK, Wilson | Error handler | Report an invalid operation and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44BF](calls/44.md#s44BF) | [00:257B](rom.md#p00257B) | `ErrBreak` | TI, TI SDK, Wilson | Error handler | Report a user break and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44C2](calls/44.md#s44C2) | [00:257F](rom.md#p00257F) | `ErrStat` | TI, TI SDK, Wilson | Error handler | Report a statistics error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44C5](calls/44.md#s44C5) | [00:2587](rom.md#p002587) | `ErrSignChange` | TI, TI SDK, Wilson | Error handler | Report a missing sign change in the search interval and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44C8](calls/44.md#s44C8) | [00:258B](rom.md#p00258B) | `ErrIterations` | TI, TI SDK, Wilson | Error handler | Report an exceeded iteration limit and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44CB](calls/44.md#s44CB) | [00:258F](rom.md#p00258F) | `ErrBadGuess` | TI, TI SDK, Wilson | Error handler | Report an unsuitable initial guess and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44CE](calls/44.md#s44CE) | [00:2593](rom.md#p002593) | `ErrTolTooSmall` | TI, TI SDK, Wilson | Error handler | Report a tolerance too small for the calculation and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44D1](calls/44.md#s44D1) | [00:2597](rom.md#p002597) | `ErrStatPlot` | TI, TI SDK, Wilson | Error handler | Report a statistical plot error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44D4](calls/44.md#s44D4) | [00:25C7](rom.md#p0025C7) | `ErrLinkXmit` | TI, TI SDK, Wilson | Error handler | Report a link transmission error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44D7](calls/44.md#s44D7) | [00:25C9](rom.md#p0025C9) | `JError` | TI, TI SDK, WikiTI, Wilson | Error handler | Transfer control to the OS error handler with the error code in A. |
| [$44DA](calls/44.md#s44DA) | [00:260B](rom.md#p00260B) | `noErrorEntry` | Wilson | Return | Enter the shared stack-restoration path without raising a new error. |
| [$44DD](calls/44.md#s44DD) | [00:260C](rom.md#p00260C) | `pushErrorHandleR` | Wilson | [Nested handlers](live.md#frames) | Install an error handler at HL. Resume the caller with a ten-byte error frame still on the hardware stack. |
| [$44E0](calls/44.md#s44E0) | [00:2632](rom.md#p002632) | `popErrorHandleR` | Wilson | Return | Remove the current error frame and reinstate the previous handler. |
| [$44E3](calls/44.md#s44E3) | [00:2642](rom.md#p002642) | `StrCopy` | TI, TI SDK | Return | Copy a zero-terminated string. |
| [$44E6](calls/44.md#s44E6) | [00:264A](rom.md#p00264A) | `StrCat` | WikiTI | Return | Append a string to the end of another string. |
| [$44E9](calls/44.md#s44E9) | [00:2654](rom.md#p002654) | `isInSet` | Wilson | Return | Test whether the supplied character belongs to a set. |
| [$44EC](calls/44.md#s44EC) | [19:69A1](rom.md#p1969A1) | `sDone` | Wilson | Return | Build the name of the current graph equation in OP1. |
| [$44EF](calls/44.md#s44EF) | [19:69B3](rom.md#p1969B3) | `serrort` | Wilson | Return | Build the equation name in OP1 from the supplied index. |
| [$44F2](calls/44.md#s44F2) | [00:2B71](rom.md#p002B71) | `OffPageJump` | WikiTI | Return | Transfer control through an inline bank and address descriptor. |
| [$44F5](calls/44.md#s44F5) | [00:2B9E](rom.md#p002B9E) | `sUnderScr` | Wilson | Return | Restore the saved page from the hardware stack on the return path. |
| [$44F8](calls/44.md#s44F8) | [00:2BA6](rom.md#p002BA6) | `sFAIL` | Wilson | Return | Transfer control to the target encoded after the calling instruction. |
| [$44FB](calls/44.md#s44FB) | [00:2BBD](rom.md#p002BBD) | `sName` | Wilson | Return | Scan application pages and report the page number. |
| [$44FE](calls/44.md#s44FE) | [01:55BC](rom.md#p0155BC) | `sOK` | Wilson | Return | Read an LCD data byte using the controller’s two-read sequence. |

<a id="q45"></a>
## $45xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4501](calls/45.md#s4501) | [01:55F4](rom.md#p0155F4) | `PutMap` | TI, TI SDK, WikiTI, Wilson | Return | Draw one large-font character at the text cursor without advancing it. |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | `PutC` | TI, TI SDK, WikiTI, Wilson | Return | Print a character and advance the text cursor. |
| [$4507](calls/45.md#s4507) | [01:5752](rom.md#p015752) | `DispHL` | TI, TI SDK, Wilson | Return | Print the unsigned integer in HL in decimal. |
| [$450A](calls/45.md#s450A) | [01:5795](rom.md#p015795) | `PutS` | TI, TI SDK, WikiTI, Wilson | Return | Print a zero-terminated string from HL until its end or the window boundary. |
| [$450D](calls/45.md#s450D) | [01:57AE](rom.md#p0157AE) | `PutPSB` | TI, TI SDK | Return | Print a length-prefixed string using its leading byte as the count. |
| [$4510](calls/45.md#s4510) | [01:57CF](rom.md#p0157CF) | `PutPS` | TI, TI SDK, Wilson | Return | Print a length-prefixed string and advance past its bytes. |
| [$4513](calls/45.md#s4513) | [01:57E5](rom.md#p0157E5) | `wputps` | Wilson | Return | Print a length-prefixed string within the text window. |
| [$4516](calls/45.md#s4516) | [01:57F3](rom.md#p0157F3) | `putbuf` | Wilson | Return | Show the visible part of an edit buffer with an ellipsis for hidden text. |
| [$4519](calls/45.md#s4519) | [01:57F4](rom.md#p0157F4) | `putbuf1` | Wilson | Return | Display the editor’s clipped text with an ellipsis. |
| [$451C](calls/45.md#s451C) | [01:5897](rom.md#p015897) | `wputc` | Wilson | Return | Print a character at the window cursor. |
| [$451F](calls/45.md#s451F) | [01:5943](rom.md#p015943) | `wputs` | Wilson | Return | Print a string within the current text window. |
| [$4522](calls/45.md#s4522) | [01:5957](rom.md#p015957) | `WPutSEOL` | WikiTI | Return | Draw the string for the remainder of a window line. |
| [$4525](calls/45.md#s4525) | [01:5974](rom.md#p015974) | `wdispEOL` | Wilson | Return | Redraw the edit text from the cursor through the end of the line. |
| [$4528](calls/45.md#s4528) | [01:5999](rom.md#p015999) | `whomeup` | Wilson | Return | Move the window cursor to its origin. |
| [$452B](calls/45.md#s452B) | [01:59AC](rom.md#p0159AC) | `setNumWindow` | Wilson | Return | Initialize the numeric editing window from the current cursor position. |
| [$452E](calls/45.md#s452E) | [01:59E7](rom.md#p0159E7) | `NewLine` | TI, TI SDK, WikiTI | Return | Start a new line, scrolling the window if necessary. |
| [$4531](calls/45.md#s4531) | [01:5A63](rom.md#p015A63) | `moveDown` | Wilson | Return | Move the text position down one row. |
| [$4534](calls/45.md#s4534) | [01:5A71](rom.md#p015A71) | `scrollUp` | Wilson | Return | Scroll the current text area upward. |
| [$4537](calls/45.md#s4537) | [01:5AAF](rom.md#p015AAF) | `shrinkWindow` | Wilson | Return | Reduce the active text window. |
| [$453A](calls/45.md#s453A) | [01:5AC3](rom.md#p015AC3) | `moveUp` | Wilson | Return | Move the text position up one row. |
| [$453D](calls/45.md#s453D) | [01:5AF6](rom.md#p015AF6) | `scrollDown` | Wilson | Return | Scroll the current text area downward. |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | `ClrLCDFull` | TI, TI SDK, WikiTI, Wilson | Return | Clear the entire LCD. |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | `ClrLCD` | TI, TI SDK, WikiTI, Wilson | Return | Clear the LCD area selected by the display mode. |
| [$4546](calls/45.md#s4546) | [01:5BEE](rom.md#p015BEE) | `ClrScrnFull` | TI, TI SDK, WikiTI, Wilson | Return | Clear the entire text display and its shadow. |
| [$4549](calls/45.md#s4549) | [01:5BF3](rom.md#p015BF3) | `ClrScrn` | TI, TI SDK, WikiTI, Wilson | Return | Clear the current text display and its shadow. |
| [$454C](calls/45.md#s454C) | [01:5BFB](rom.md#p015BFB) | `ClrTxtShd` | TI, TI SDK, Wilson | Return | Erase the saved large-font character grid in RAM. |
| [$454F](calls/45.md#s454F) | [01:5C09](rom.md#p015C09) | `ClrWindow` | WikiTI, Wilson | Return | Clear the active text window. |
| [$4552](calls/45.md#s4552) | [01:5C51](rom.md#p015C51) | `EraseEOL` | TI, TI SDK, Wilson | Return | Erase from the cursor to the end of the line. |
| [$4555](calls/45.md#s4555) | [01:5C80](rom.md#p015C80) | `EraseEOW` | WikiTI, Wilson | Return | Erase from the cursor to the end of the window. |
| [$4558](calls/45.md#s4558) | [01:5C9F](rom.md#p015C9F) | `HomeUp` | WikiTI, Wilson | Return | Set curCol to zero and curRow to winTop. If the window starts on row 1, the cursor goes to row 1. |
| [$455B](calls/45.md#s455B) | [01:5CAA](rom.md#p015CAA) | `getcurloc` | Wilson | Return | Locate the current cursor position in the text buffer. |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | `VPutMap` | TI, TI SDK, WikiTI, Wilson | Return | Draw one variable-width character at the pen position. |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | `VPutS` | TI, TI SDK, WikiTI, Wilson | Return | Print a zero-terminated small-font string. |
| [$4564](calls/45.md#s4564) | [01:5EAF](rom.md#p015EAF) | `VPutSN` | TI, TI SDK, Wilson | Return | Draw a bounded number of small-font characters. |
| [$4567](calls/45.md#s4567) | [01:5EC1](rom.md#p015EC1) | `vputsnG` | Wilson | Return | Draw a counted string in the small font on the graph screen. |
| [$456A](calls/45.md#s456A) | [01:5F2E](rom.md#p015F2E) | `vputsnT` | Wilson | Return | Draw a counted string in the small font on the text screen. |
| [$456D](calls/45.md#s456D) | [01:5F59](rom.md#p015F59) | `RunIndicOn` | TI, TI SDK, WikiTI, Wilson | Return | Enable the running indicator. |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | `RunIndicOff` | TI, TI SDK, WikiTI, Wilson | Return | Disable the running indicator. |
| [$4573](calls/45.md#s4573) | [01:5FA8](rom.md#p015FA8) | `saveCmdShadow` | Wilson | Return | Save the cursor and editing state with $4576, then copy all 128 textShadow bytes to cmdShadow. |
| [$4576](calls/45.md#s4576) | [01:5FBD](rom.md#p015FBD) | `saveShadow` | Wilson | Return | Save curRow, curCol, winTop, the ALPHA state and the insert-mode bit at $8588–$858C. Use $4573 to save the text cells too. |
| [$4579](calls/45.md#s4579) | [01:5FF2](rom.md#p015FF2) | `rstrShadow` | Wilson | Return | Restore the saved text shadow. |
| [$457C](calls/45.md#s457C) | [01:6048](rom.md#p016048) | `rstrpartial` | Wilson | Return | Restore part of the saved display. |
| [$457F](calls/45.md#s457F) | [01:6055](rom.md#p016055) | `rstrCurRow` | Wilson | Return | Redraw the current text row. |
| [$4582](calls/45.md#s4582) | [01:6064](rom.md#p016064) | `rstrUnderMenu` | Wilson | Return | Restore the text under a menu. |
| [$4585](calls/45.md#s4585) | [01:6087](rom.md#p016087) | `rstrbotrow` | Wilson | Return | Restore the bottom text row. |
| [$4588](calls/45.md#s4588) | [01:6096](rom.md#p016096) | `saveTR` | Wilson | Return | Save the top-right display area. |
| [$458B](calls/45.md#s458B) | [01:60D3](rom.md#p0160D3) | `restoreTR` | Wilson | Return | Restore the top-right display area. |
| [$458E](calls/45.md#s458E) | [01:610D](rom.md#p01610D) | `GetKeyPress` | Wilson | Return | Convert a calculator token into its associated key code. |
| [$4591](calls/45.md#s4591) | [01:6113](rom.md#p016113) | `GetTokLen` | TI, TI SDK, Wilson | Return | Determine the length associated with a calculator token. |
| [$4594](calls/45.md#s4594) | [01:6118](rom.md#p016118) | `Get_Tok_Strng` | TI, TI SDK, WikiTI | Return | Look up the display text for a token. |
| [$4597](calls/45.md#s4597) | [01:6130](rom.md#p016130) | `GETTOKSTRING` | Wilson | Return | Obtain a token’s printable string. |
| [$459A](calls/45.md#s459A) | [01:61E9](rom.md#p0161E9) | `PUTBPATBUF2` | Wilson | Return | Print a portion of the edit buffer. |
| [$459D](calls/45.md#s459D) | [01:61F1](rom.md#p0161F1) | `PUTBPATBUF` | Wilson | Return | Draw edit-buffer text at the current text position. |
| [$45A0](calls/45.md#s45A0) | [01:61F4](rom.md#p0161F4) | `putbPAT` | Wilson | Return | Draw a token in the editor near the insertion point. |
| [$45A3](calls/45.md#s45A3) | [01:6286](rom.md#p016286) | `putcCheckScrolL` | Wilson | Return | Print a character while checking for scrolling. |
| [$45A6](calls/45.md#s45A6) | [01:62BF](rom.md#p0162BF) | `DispEOL` | TI, TI SDK, Wilson | Return | Draw the edit text after the cursor to the end of the line. |
| [$45A9](calls/45.md#s45A9) | [01:62F0](rom.md#p0162F0) | `fdispEOL` | Wilson | Return | Refresh the end of the line during editing. |
| [$45AC](calls/45.md#s45AC) | [01:6376](rom.md#p016376) | `MAKEROWCMD` | Wilson | Return | Convert a text row to an LCD row command. |
| [$45AF](calls/45.md#s45AF) | [01:637C](rom.md#p01637C) | `TOTOSTRP` | Wilson | Return | Copy characters into the conversion buffer up to its size limit. |
| [$45B2](calls/45.md#s45B2) | [01:6390](rom.md#p016390) | `SETVARNAME` | Wilson | Return | Build a variable prompt such as ABC=? from the name in OP1. |
| [$45B5](calls/45.md#s45B5) | [01:63D0](rom.md#p0163D0) | `DispDone` | TI, TI SDK, WikiTI, Wilson | Return | Print Done at the right edge of the text window. |
| [$45B8](calls/45.md#s45B8) | [01:63E8](rom.md#p0163E8) | `finishoutput` | Wilson | Return | Finish the current text output operation. |
| [$45BB](calls/45.md#s45BB) | [05:797A](rom.md#p05797A) | `curBlink` | Wilson | Return | Update the blinking text cursor. |
| [$45BE](calls/45.md#s45BE) | [05:7994](rom.md#p057994) | `CursorOff` | TI, TI SDK, WikiTI, Wilson | Return | Turn off the cursor. |
| [$45C1](calls/45.md#s45C1) | [05:79C3](rom.md#p0579C3) | `hideCursor` | Wilson | Return | Temporarily hide the displayed cursor. |
| [$45C4](calls/45.md#s45C4) | [05:7A44](rom.md#p057A44) | `CursorOn` | TI, TI SDK, WikiTI, Wilson | Return | Enable the cursor. |
| [$45C7](calls/45.md#s45C7) | [05:7A54](rom.md#p057A54) | `showCursor` | Wilson | Return | Show the cursor at its current position. |
| [$45CA](calls/45.md#s45CA) | [01:6666](rom.md#p016666) | `KeyToString` | TI, TI SDK, Wilson | Return | Find the display string for a key. |
| [$45CD](calls/45.md#s45CD) | [19:4E8E](rom.md#p194E8E) | `PullDownChk` | WikiTI | Return | Check the current pull-down menu state. |
| [$45D0](calls/45.md#s45D0) | [19:4EA9](rom.md#p194EA9) | `MenuCatCommon` | Wilson | Return | Process keys shared by menus and the CATALOG. |
| [$45D3](calls/45.md#s45D3) | [19:4ED6](rom.md#p194ED6) | `ZIfCatalog` | Wilson | Return | Select CATALOG context $45 in RAM. |
| [$45D6](calls/45.md#s45D6) | [19:5046](rom.md#p195046) | `ZIfMatrixMenu` | Wilson | Return | Check whether the matrix menu is available in the current context. |
| [$45D9](calls/45.md#s45D9) | [19:505A](rom.md#p19505A) | `LoadMenuNum` | Wilson | Return | Activate the menu selected by A. |
| [$45DC](calls/45.md#s45DC) | [19:505C](rom.md#p19505C) | `LoadMenuNumL` | Wilson | Return | Activate a numbered menu using L for its initial selection. |
| [$45DF](calls/45.md#s45DF) | [19:54FC](rom.md#p1954FC) | `MenCatRet` | Wilson | Return | Complete a menu selection and update the saved choice. |
| [$45E2](calls/45.md#s45E2) | [19:5845](rom.md#p195845) | `ClassifyMenuKey` | Research | Return | Test a menu or CATALOG key before treating it as a letter or digit. The complete set of accepted characters is still uncertain. |
| [$45E5](calls/45.md#s45E5) | [19:5883](rom.md#p195883) | `MenuEdKey` | Wilson | Return | Process a key while editing a menu selection. |
| [$45E8](calls/45.md#s45E8) | [19:5BD6](rom.md#p195BD6) | `SaveContextFlags` | Research | Return | Save the current application, cursor and graph-style flags so a menu can temporarily change the way the screen behaves. |
| [$45EB](calls/45.md#s45EB) | [19:5BEF](rom.md#p195BEF) | `notalphnum` | Wilson | Return | Clear editing and cursor flags when changing contexts. |
| [$45EE](calls/45.md#s45EE) | [19:5C14](rom.md#p195C14) | `SaveSavedFlags` | Wilson | Return | Recover the saved application and cursor flags. |
| [$45F1](calls/45.md#s45F1) | [19:5C35](rom.md#p195C35) | `SetMenuFlags` | Wilson | Return | Test the current context before changing the menu flags. |
| [$45F4](calls/45.md#s45F4) | [19:5F16](rom.md#p195F16) | `RstrSomeFlags` | Wilson | Return | Display the name of a list from its token. |
| [$45F7](calls/45.md#s45F7) | [19:60EC](rom.md#p1960EC) | `RstrOScreen` | Wilson | Return | Restore the LCD image saved at $86EC. |
| [$45FA](calls/45.md#s45FA) | [19:610D](rom.md#p19610D) | `SaveOScreen` | Wilson | Return | Copy the LCD image into the 768-byte buffer at $86EC. |
| [$45FD](calls/45.md#s45FD) | [19:684B](rom.md#p19684B) | `dispListName` | Wilson | Return | Display a list name from the bytes at HL. |

<a id="q46"></a>
## $46xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4600](calls/46.md#s4600) | [19:686D](rom.md#p19686D) | `PrevContext` | WikiTI | Return | Check whether a previous context can be restored. |
| [$4603](calls/46.md#s4603) | [19:6880](rom.md#p196880) | `CompareContext` | WikiTI | Return | Compare A with the table of recognized context codes. |
| [$4606](calls/46.md#s4606) | [02:4000](rom.md#p024000) | `AdrMRow` | TI, TI SDK, Wilson | Return | Find the first element of matrix row B. |
| [$4609](calls/46.md#s4609) | [02:4002](rom.md#p024002) | `AdrMEle` | TI, TI SDK, Wilson | Return | Find the address of matrix element B,C using one-based indices. |
| [$460C](calls/46.md#s460C) | [02:402C](rom.md#p02402C) | `GETMATOP1A` | Wilson | Return | Read an element of the matrix pointed to by $84D7 into OP1. |
| [$460F](calls/46.md#s460F) | [02:403C](rom.md#p02403C) | `GETM1TOOP1` | Wilson | Return | Read an element of the first matrix into OP1 using saved indices. |
| [$4612](calls/46.md#s4612) | [02:4040](rom.md#p024040) | `GETM1TOP1A` | Wilson | Return | Read an element of the first matrix into OP1 using the supplied indices. |
| [$4615](calls/46.md#s4615) | [02:4044](rom.md#p024044) | `GetMToOP1` | TI, TI SDK, Wilson | Return | Read row B, column C of the matrix at DE into OP1. |
| [$4618](calls/46.md#s4618) | [02:405E](rom.md#p02405E) | `PUTTOM1A` | Wilson | Return | Write OP1 into the selected element of the first matrix. |
| [$461B](calls/46.md#s461B) | [02:4068](rom.md#p024068) | `PUTTOMA1` | Wilson | Return | Write OP1 into the matrix addressed through $84D7. |
| [$461E](calls/46.md#s461E) | [02:406C](rom.md#p02406C) | `PutToMat` | TI, TI SDK, Wilson | Return | Write OP1 into row B, column C of the matrix at DE. |
| [$4621](calls/46.md#s4621) | [02:4090](rom.md#p024090) | `MAT_EL_DIV` | Wilson | Return | Combine two matrices element by element. The tested operation subtracts the second from the first. |
| [$4624](calls/46.md#s4624) | [02:448F](rom.md#p02448F) | `CMATFUN` | Wilson | Return | Apply a selected operation to each matrix element. Operation zero negates the elements. |
| [$4627](calls/46.md#s4627) | [02:4639](rom.md#p024639) | `ROWECH_POLY` | Wilson | Return | Perform row reduction on a matrix in place. |
| [$462A](calls/46.md#s462A) | [02:464F](rom.md#p02464F) | `ROWECHELON` | Wilson | Return | Reduce the matrix by elementary row operations. |
| [$462D](calls/46.md#s462D) | [02:4785](rom.md#p024785) | `AdrLEle` | TI, TI SDK, Wilson | Return | Calculate the address of one real list element from its one-based index. |
| [$4630](calls/46.md#s4630) | [02:479B](rom.md#p02479B) | `GETL1TOOP1` | Wilson | Return | Read the saved element of the first list into OP1. |
| [$4633](calls/46.md#s4633) | [02:479E](rom.md#p02479E) | `GETL1TOP1A` | Wilson | Return | Read element HL of the first list into OP1. |
| [$4636](calls/46.md#s4636) | [02:47A2](rom.md#p0247A2) | `GetLToOP1` | TI, TI SDK, Wilson | Return | Read element HL of the list at DE into OP1. |
| [$4639](calls/46.md#s4639) | [02:47AE](rom.md#p0247AE) | `GETL1TOOP2` | Wilson | Return | Read the saved element of the first list into OP2. |
| [$463C](calls/46.md#s463C) | [02:47B1](rom.md#p0247B1) | `GETL1TOP2A` | Wilson | Return | Read element HL of the first list into OP2. |
| [$463F](calls/46.md#s463F) | [02:47C0](rom.md#p0247C0) | `GETL2TOP1A` | Wilson | Return | Read element HL of the second list into OP1. |
| [$4642](calls/46.md#s4642) | [02:47D8](rom.md#p0247D8) | `PUTTOLA1` | Wilson | Return | Store OP1 into the selected element of the first list. |
| [$4645](calls/46.md#s4645) | [02:47DC](rom.md#p0247DC) | `PutToL` | TI, TI SDK, Wilson | Return | Write OP1 into element HL of the list at DE. |
| [$4648](calls/46.md#s4648) | [02:48F8](rom.md#p0248F8) | `MAXMINLST` | Wilson | Return | Find the position of an extreme value within a list range. |
| [$464B](calls/46.md#s464B) | [02:4950](rom.md#p024950) | `LLOW` | Wilson | Return | Find the minimum list value and its index. |
| [$464E](calls/46.md#s464E) | [02:495E](rom.md#p02495E) | `LHIGH` | Wilson | Return | Find the maximum list value and its index. |
| [$4651](calls/46.md#s4651) | [02:4969](rom.md#p024969) | `LSUM` | Wilson | Return | Add the selected list elements into OP1. |
| [$4654](calls/46.md#s4654) | [02:498C](rom.md#p02498C) | `CUMSUM` | Wilson | Return | Write successive running totals to the destination list. |
| [$4657](calls/46.md#s4657) | [02:4B39](rom.md#p024B39) | `ToFrac` | TI, TI SDK, Wilson | Return | Convert a decimal to a fraction with numerator in OP1 and denominator in OP2. |
| [$465A](calls/46.md#s465A) | [02:4CDB](rom.md#p024CDB) | `SEQSET` | Wilson | Return | Initialize a sequence calculation with the current and previous indices. |
| [$465D](calls/46.md#s465D) | [02:4D13](rom.md#p024D13) | `SEQSOLVE` | Wilson | Return | Prepare the sequence solver’s current and preceding indices. |
| [$4660](calls/46.md#s4660) | [02:4EB6](rom.md#p024EB6) | `CMP_NUM_INIT` | Wilson | Return | Count numeric slots before the end marker. |
| [$4663](calls/46.md#s4663) | [02:5028](rom.md#p025028) | `BinOPExec` | TI, TI SDK, Wilson | Return | Evaluate a two-argument operation selected by A using a stacked operand and OP1. |
| [$4666](calls/46.md#s4666) | [02:577C](rom.md#p02577C) | `EXMEAN1` | Wilson | Return | Calculate the mean of the list values. |
| [$4669](calls/46.md#s4669) | [02:593E](rom.md#p02593E) | `SET2MVLPTRS` | Wilson | Return | Resolve two list or matrix names to their data pointers. |
| [$466C](calls/46.md#s466C) | [02:5985](rom.md#p025985) | `SETMAT1` | Wilson | Return | Locate the first matrix and record its dimensions. |
| [$466F](calls/46.md#s466F) | [02:59AF](rom.md#p0259AF) | `CREATETLIST` | Wilson | Return | Allocate a temporary real list with HL elements. DE points to the count and OP1 holds the list descriptor. |
| [$4672](calls/46.md#s4672) | [02:59D8](rom.md#p0259D8) | `UnOPExec` | TI, TI SDK, Wilson | Return | Evaluate a one-argument operation selected by the calculator token. |
| [$4675](calls/46.md#s4675) | [02:5FD9](rom.md#p025FD9) | `ThreeExec` | TI, TI SDK, Wilson | Return | Dispatch a three-argument operation, including numerical differentiation. |
| [$4678](calls/46.md#s4678) | [02:6333](rom.md#p026333) | `RESTOREERRNO` | Wilson | Error handler | Restore the saved error number and transfer to the handler. |
| [$467B](calls/46.md#s467B) | [02:639C](rom.md#p02639C) | `FourExec` | TI, TI SDK, Wilson | Return | Dispatch a four-argument operation, including normal distribution calculations. |
| [$467E](calls/46.md#s467E) | [02:64C6](rom.md#p0264C6) | `FiveExec` | TI, TI SDK, Wilson | Return | Dispatch a five-argument operation, including numerical integration. |
| [$4681](calls/46.md#s4681) | [00:28FD](rom.md#p0028FD) | `CPYTO2ES1` | Wilson | Return | Copy the second entry from the top of the expression stack into OP2 without popping it. |
| [$4684](calls/46.md#s4684) | [00:2902](rom.md#p002902) | `CPYTO6ES1` | Wilson | Return | Copy the second entry from the top of the expression stack into OP6 without popping it. |
| [$4687](calls/46.md#s4687) | [00:2907](rom.md#p002907) | `CPYTO1ES1` | Wilson | Return | Copy the second entry from the top of the expression stack into OP1 without popping it. |
| [$468A](calls/46.md#s468A) | [00:2910](rom.md#p002910) | `CPYTO3ES1` | Wilson | Return | Copy the second entry from the top of the expression stack into OP3 without popping it. |
| [$468D](calls/46.md#s468D) | [00:2915](rom.md#p002915) | `CPYTO3ES2` | Wilson | Return | Copy the third entry from the top of the expression stack into OP3 without popping it. |
| [$4690](calls/46.md#s4690) | [00:291A](rom.md#p00291A) | `CPYTO2ES2` | Wilson | Return | Copy the third entry from the top of the expression stack into OP2 without popping it. |
| [$4693](calls/46.md#s4693) | [00:291F](rom.md#p00291F) | `CPYTO1ES2` | Wilson | Return | Copy the third entry from the top of the expression stack into OP1 without popping it. |
| [$4696](calls/46.md#s4696) | [00:292D](rom.md#p00292D) | `CPYTO2ES3` | Wilson | Return | Copy the fourth entry from the top of the expression stack into OP2 without popping it. |
| [$4699](calls/46.md#s4699) | [00:2935](rom.md#p002935) | `CPYTO1ES3` | Wilson | Return | Copy the fourth entry from the top of the expression stack into OP1 without popping it. |
| [$469C](calls/46.md#s469C) | [00:2940](rom.md#p002940) | `CPYTO3ES4` | Wilson | Return | Copy the fifth entry from the top of the expression stack into OP3 without popping it. |
| [$469F](calls/46.md#s469F) | [00:2945](rom.md#p002945) | `CPYTO6ES3` | Wilson | Return | Copy the fourth entry from the top of the expression stack into OP6 without popping it. |
| [$46A2](calls/46.md#s46A2) | [00:294A](rom.md#p00294A) | `CPYTO2ES4` | Wilson | Return | Copy the fifth entry from the top of the expression stack into OP2 without popping it. |
| [$46A5](calls/46.md#s46A5) | [00:294F](rom.md#p00294F) | `CPYTO1ES4` | Wilson | Return | Copy the fifth entry from the top of the expression stack into OP1 without popping it. |
| [$46A8](calls/46.md#s46A8) | [00:2956](rom.md#p002956) | `CPYTO2ES5` | Wilson | Return | Copy the sixth entry from the top of the expression stack into OP2 without popping it. |
| [$46AB](calls/46.md#s46AB) | [00:295B](rom.md#p00295B) | `CPYTO1ES5` | Wilson | Return | Copy the sixth entry from the top of the expression stack into OP1 without popping it. |
| [$46AE](calls/46.md#s46AE) | [00:2962](rom.md#p002962) | `CPYTO4EST` | Wilson | Return | Copy the top entry on the expression stack into OP4 without popping it. |
| [$46B1](calls/46.md#s46B1) | [00:2967](rom.md#p002967) | `CPYTO2EST` | Wilson | Return | Copy the top entry on the expression stack into OP2 without popping it. |
| [$46B4](calls/46.md#s46B4) | [00:296C](rom.md#p00296C) | `CPYTO1EST` | Wilson | Return | Copy the top entry on the expression stack into OP1 without popping it. |
| [$46B7](calls/46.md#s46B7) | [00:2975](rom.md#p002975) | `CPYTO2ES6` | Wilson | Return | Copy the seventh entry from the top of the expression stack into OP2 without popping it. |
| [$46BA](calls/46.md#s46BA) | [00:297A](rom.md#p00297A) | `CPYTO1ES6` | Wilson | Return | Copy the seventh entry from the top of the expression stack into OP1 without popping it. |
| [$46BD](calls/46.md#s46BD) | [00:2981](rom.md#p002981) | `CPYTO2ES7` | Wilson | Return | Copy the eighth entry from the top of the expression stack into OP2 without popping it. |
| [$46C0](calls/46.md#s46C0) | [00:2986](rom.md#p002986) | `CPYTO1ES7` | Wilson | Return | Copy the eighth entry from the top of the expression stack into OP1 without popping it. |
| [$46C3](calls/46.md#s46C3) | [00:298D](rom.md#p00298D) | `CPYTO2ES8` | Wilson | Return | Copy the ninth entry from the top of the expression stack into OP2 without popping it. |
| [$46C6](calls/46.md#s46C6) | [00:2992](rom.md#p002992) | `CPYTO1ES8` | Wilson | Return | Copy the ninth entry from the top of the expression stack into OP1 without popping it. |
| [$46C9](calls/46.md#s46C9) | [00:2999](rom.md#p002999) | `CPYTO1ES9` | Wilson | Return | Copy the tenth entry from the top of the expression stack into OP1 without popping it. |
| [$46CC](calls/46.md#s46CC) | [00:299E](rom.md#p00299E) | `CPYTO2ES9` | Wilson | Return | Copy the tenth entry from the top of the expression stack into OP2 without popping it. |
| [$46CF](calls/46.md#s46CF) | [00:29AA](rom.md#p0029AA) | `CPYTO2ES10` | Wilson | Return | Copy the eleventh entry from the top of the expression stack into OP2 without popping it. |
| [$46D2](calls/46.md#s46D2) | [00:29AF](rom.md#p0029AF) | `CPYTO1ES10` | Wilson | Return | Copy the eleventh entry from the top of the expression stack into OP1 without popping it. |
| [$46D5](calls/46.md#s46D5) | [00:29B6](rom.md#p0029B6) | `CPYTO2ES11` | Wilson | Return | Copy the twelfth entry from the top of the expression stack into OP2 without popping it. |
| [$46D8](calls/46.md#s46D8) | [00:29BB](rom.md#p0029BB) | `CPYTO1ES11` | Wilson | Return | Copy the twelfth entry from the top of the expression stack into OP1 without popping it. |
| [$46DB](calls/46.md#s46DB) | [00:29C2](rom.md#p0029C2) | `CPYTO2ES12` | Wilson | Return | Copy the thirteenth entry from the top of the expression stack into OP2 without popping it. |
| [$46DE](calls/46.md#s46DE) | [00:29C7](rom.md#p0029C7) | `CPYTO1ES12` | Wilson | Return | Copy the thirteenth entry from the top of the expression stack into OP1 without popping it. |
| [$46E1](calls/46.md#s46E1) | [00:29CE](rom.md#p0029CE) | `CPYTO2ES13` | Wilson | Return | Copy the fourteenth entry from the top of the expression stack into OP2 without popping it. |
| [$46E4](calls/46.md#s46E4) | [00:29D3](rom.md#p0029D3) | `CPYTO1ES13` | Wilson | Return | Copy the fourteenth entry from the top of the expression stack into OP1 without popping it. |
| [$46E7](calls/46.md#s46E7) | [00:29DA](rom.md#p0029DA) | `CPYTO1ES14` | Wilson | Return | Copy the fifteenth entry from the top of the expression stack into OP1 without popping it. |
| [$46EA](calls/46.md#s46EA) | [00:29E1](rom.md#p0029E1) | `CPYTO1ES16` | Wilson | Return | Copy the seventeenth entry from the top of the expression stack into OP1 without popping it. |
| [$46ED](calls/46.md#s46ED) | [00:29E8](rom.md#p0029E8) | `CPYTO1ES17` | Wilson | Return | Copy the eighteenth entry from the top of the expression stack into OP1 without popping it. |
| [$46F0](calls/46.md#s46F0) | [00:29EF](rom.md#p0029EF) | `CPYTO1ES18` | Wilson | Return | Copy the nineteenth entry from the top of the expression stack into OP1 without popping it. |
| [$46F3](calls/46.md#s46F3) | [00:29FA](rom.md#p0029FA) | `CPYTO1ES15` | Wilson | Return | Copy the sixteenth entry from the top of the expression stack into OP1 without popping it. |
| [$46F6](calls/46.md#s46F6) | [00:2A01](rom.md#p002A01) | `CPYTO2ES15` | Wilson | Return | Copy the sixteenth entry from the top of the expression stack into OP2 without popping it. |
| [$46F9](calls/46.md#s46F9) | [00:2A0B](rom.md#p002A0B) | `CPYO1TOEST` | Wilson | Return | Replace the top entry on the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$46FC](calls/46.md#s46FC) | [00:2A14](rom.md#p002A14) | `CPYO1TOES1` | Wilson | Return | Replace the second entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$46FF](calls/46.md#s46FF) | [00:2A26](rom.md#p002A26) | `CPYO6TOES1` | Wilson | Return | Replace the second entry from the top of the expression stack with the nine bytes in OP6. The stack pointer stays in place. |

<a id="q47"></a>
## $47xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4702](calls/47.md#s4702) | [00:2A2B](rom.md#p002A2B) | `CPYO6TOES3` | Wilson | Return | Replace the fourth entry from the top of the expression stack with the nine bytes in OP6. The stack pointer stays in place. |
| [$4705](calls/47.md#s4705) | [00:2A32](rom.md#p002A32) | `CPYO1TOES2` | Wilson | Return | Replace the third entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4708](calls/47.md#s4708) | [00:2A36](rom.md#p002A36) | `CPYO2TOES2` | Wilson | Return | Replace the third entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$470B](calls/47.md#s470B) | [00:2A3D](rom.md#p002A3D) | `CPYO1TOES3` | Wilson | Return | Replace the fourth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$470E](calls/47.md#s470E) | [00:2A41](rom.md#p002A41) | `CopyOP1ToES4` | Research | Return | Copy the nine-byte value in OP1 into expression stack slot ES4, the fifth slot from the top. Leave the stack pointer unchanged. |
| [$4711](calls/47.md#s4711) | [00:2A45](rom.md#p002A45) | `CPYO1TOES5` | Wilson | Return | Replace the sixth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4714](calls/47.md#s4714) | [00:2A49](rom.md#p002A49) | `CPYO1TOES6` | Wilson | Return | Replace the seventh entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4717](calls/47.md#s4717) | [00:2A4D](rom.md#p002A4D) | `CPYO1TOES7` | Wilson | Return | Replace the eighth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$471A](calls/47.md#s471A) | [00:2A59](rom.md#p002A59) | `CPYO2TOES4` | Wilson | Return | Replace the fifth entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$471D](calls/47.md#s471D) | [00:2A5D](rom.md#p002A5D) | `CPYO2TOES5` | Wilson | Return | Replace the sixth entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4720](calls/47.md#s4720) | [00:2A61](rom.md#p002A61) | `CPYO2TOES6` | Wilson | Return | Replace the seventh entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4723](calls/47.md#s4723) | [00:2A65](rom.md#p002A65) | `CPYO2TOES7` | Wilson | Return | Replace the eighth entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4726](calls/47.md#s4726) | [00:2A69](rom.md#p002A69) | `CPYO2TOES8` | Wilson | Return | Replace the ninth entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$4729](calls/47.md#s4729) | [00:2A6D](rom.md#p002A6D) | `CPYO2TOES9` | Wilson | Return | Replace the tenth entry from the top of the expression stack with the nine bytes in OP2. The stack pointer stays in place. |
| [$472C](calls/47.md#s472C) | [00:2A79](rom.md#p002A79) | `CPYO1TOES8` | Wilson | Return | Replace the ninth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$472F](calls/47.md#s472F) | [00:2A7D](rom.md#p002A7D) | `CPYO1TOES9` | Wilson | Return | Replace the tenth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4732](calls/47.md#s4732) | [00:2A81](rom.md#p002A81) | `CPYO1TOES10` | Wilson | Return | Replace the eleventh entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4735](calls/47.md#s4735) | [00:2A85](rom.md#p002A85) | `CPYO1TOES11` | Wilson | Return | Replace the twelfth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4738](calls/47.md#s4738) | [00:2A89](rom.md#p002A89) | `CPYO1TOES12` | Wilson | Return | Replace the thirteenth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$473B](calls/47.md#s473B) | [00:2A91](rom.md#p002A91) | `CPYO1TOES13` | Wilson | Return | Replace the fourteenth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$473E](calls/47.md#s473E) | [00:2A95](rom.md#p002A95) | `CPYO1TOES14` | Wilson | Return | Replace the fifteenth entry from the top of the expression stack with the nine bytes in OP1. The stack pointer stays in place. |
| [$4741](calls/47.md#s4741) | [02:6590](rom.md#p026590) | `CPYO1TOES15` | Wilson | Return | Evaluate an equation at the argument on the Floating Point Stack. The equation name determines whether the independent variable is X, T or θ. |
| [$4744](calls/47.md#s4744) | [03:4315](rom.md#p034315) | `EVALF3A` | Wilson | Return | Read and consume the pending key and scan-code latches. |
| [$4747](calls/47.md#s4747) | [03:43C1](rom.md#p0343C1) | `GetK` | Wilson | Return | Display a title on the first row and move the text window below it. |
| [$474A](calls/47.md#s474A) | [03:44F5](rom.md#p0344F5) | `setTitlE` | Wilson | Return | Render the name and value of the current window setting. |
| [$474D](calls/47.md#s474D) | [03:4616](rom.md#p034616) | `dispVarVal` | Wilson | Return | Redraw the contents of an edit field with the insertion gap at its beginning. |
| [$4750](calls/47.md#s4750) | [03:464A](rom.md#p03464A) | `RecallEd` | Wilson | Return | Set up the temporary @ equation for editing. |
| [$4753](calls/47.md#s4753) | [03:465E](rom.md#p03465E) | `createNumEditBuf` | Wilson | Return | Allocate the numeric edit buffer as a temporary equation named @. |
| [$4756](calls/47.md#s4756) | [03:4671](rom.md#p034671) | `CallCommonPreserveAF` | Research | Return | Let the editor handle a common key while preserving the caller’s accumulator and flags. |
| [$4759](calls/47.md#s4759) | [03:481D](rom.md#p03481D) | `CallCommon` | Wilson | Return | Apply an editor key to the active field. |
| [$475C](calls/47.md#s475C) | [03:4866](rom.md#p034866) | `CommonKeys` | Wilson | Return | Move the editing position left and repaint the visible text. |
| [$475F](calls/47.md#s475F) | [03:4933](rom.md#p034933) | `Leftmore` | Wilson | Return | Remove the token after the insertion point and redraw the remainder. |
| [$4762](calls/47.md#s4762) | [03:49C9](rom.md#p0349C9) | `fDel` | Wilson | Return | Clear the edit field and move the cursor to its beginning. |
| [$4765](calls/47.md#s4765) | [03:49DE](rom.md#p0349DE) | `fClear` | Wilson | Return | Translate a key into an editor token and insert it. |
| [$4768](calls/47.md#s4768) | [03:49E1](rom.md#p0349E1) | `finsDisp` | Wilson | Return | Insert a token at the cursor and redraw the edited line. |
| [$476B](calls/47.md#s476B) | [03:4A51](rom.md#p034A51) | `FinsDisp02` | Wilson | Return | Temporarily reposition the cursor during an editor update. |
| [$476E](calls/47.md#s476E) | [03:4A8B](rom.md#p034A8B) | `CloseEditBufNoR` | TI, TI SDK | Return | Close the editor, return the unused gap to free RAM and clear editOpen. |
| [$4771](calls/47.md#s4771) | [03:4AF2](rom.md#p034AF2) | `ReleaseBuffer` | TI, TI SDK | Return | Delete the numeric edit buffer named @ and remove its Symbol Table entry. Its space is available for reuse. |
| [$4774](calls/47.md#s4774) | [03:4B1C](rom.md#p034B1C) | `varnameToOP1hl` | Wilson | Return | Reconstruct the name in OP1 from a Symbol Table entry addressed by HL. |
| [$4777](calls/47.md#s4777) | [03:4B4D](rom.md#p034B4D) | `nameToOP1` | Wilson | Return | Read the edited variable’s name from the Symbol Table into OP1. |
| [$477A](calls/47.md#s477A) | [03:4B7C](rom.md#p034B7C) | `numPPutAway` | Wilson | Return | Save the numeric editor’s cursor and display settings. |
| [$477D](calls/47.md#s477D) | [03:4C83](rom.md#p034C83) | `numRedisp` | Wilson | Return | Restore the numeric editor’s saved display settings. |
| [$4780](calls/47.md#s4780) | [03:4C95](rom.md#p034C95) | `numError02` | Wilson | Return | Refresh the current field after a numeric editing error. |
| [$4783](calls/47.md#s4783) | [03:4D6B](rom.md#p034D6B) | `Load_SFont` | TI, TI SDK, Wilson | Return | Load a small-font glyph into RAM. |
| [$4786](calls/47.md#s4786) | [03:4D99](rom.md#p034D99) | `SFont_Len` | TI, TI SDK, WikiTI, Wilson | Return | Measure a small-font glyph. The tested ROM returns the pixel width in B. |
| [$4789](calls/47.md#s4789) | [03:57E3](rom.md#p0357E3) | `InitNumVec` | Wilson | Return | Install the numeric editor’s context routines. |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | `SetXXOP1` | TI, TI SDK, Wilson | Return | Convert the unsigned byte A into a TI real in OP1. |
| [$478F](calls/47.md#s478F) | [03:5996](rom.md#p035996) | `SetXXOP2` | TI, TI SDK, Wilson | Return | Convert A into a TI real in OP2. |
| [$4792](calls/47.md#s4792) | [03:59B1](rom.md#p0359B1) | `SetXXXXOP2` | TI, TI SDK, Wilson | Return | Convert the unsigned word HL into a TI real in OP2. |
| [$4795](calls/47.md#s4795) | [03:5A23](rom.md#p035A23) | `UCLineS` | TI, TI SDK, Wilson | Return | Erase a line using four coordinates on the Floating Point Stack. |
| [$4798](calls/47.md#s4798) | [03:5A3B](rom.md#p035A3B) | `CLine` | TI, TI SDK, Wilson | Return | Draw a line between two points supplied in the operand registers. |
| [$479B](calls/47.md#s479B) | [03:5A47](rom.md#p035A47) | `CLineS` | TI, TI SDK, Wilson | Return | Draw a line using four stacked real coordinates. |
| [$479E](calls/47.md#s479E) | [03:5D41](rom.md#p035D41) | `XRootY` | TI, TI SDK, Wilson | Return | Take the OP1-th root of OP2. |
| [$47A1](calls/47.md#s47A1) | [03:5D53](rom.md#p035D53) | `YToX` | TI, TI SDK, Wilson | Return | Raise OP2 to the power in OP1. |
| [$47A4](calls/47.md#s47A4) | [03:6006](rom.md#p036006) | `ZmStats` | TI, TI SDK, Wilson | Return | Scale the graph window to fit statistical plots. |
| [$47A7](calls/47.md#s47A7) | [03:63AF](rom.md#p0363AF) | `POINT_STAT_HLP` | Wilson | Return | Process a point on a statistical plot. |
| [$47AA](calls/47.md#s47AA) | [03:6400](rom.md#p036400) | `DRAWSPLOT` | Wilson | Return | Draw a statistical plot. |
| [$47AD](calls/47.md#s47AD) | [03:66A0](rom.md#p0366A0) | `INITNEWTRACEP` | Wilson | Return | Initialize tracing at a new plot point. |
| [$47B0](calls/47.md#s47B0) | [03:67FF](rom.md#p0367FF) | `SPLOTCOORD` | Wilson | Return | Calculate coordinates for a statistical plot point. |
| [$47B3](calls/47.md#s47B3) | [03:687F](rom.md#p03687F) | `SPLOTRIGHT` | Wilson | Return | Move the trace position right on a statistical plot. |
| [$47B6](calls/47.md#s47B6) | [03:68D6](rom.md#p0368D6) | `SPLOTLEFT` | Wilson | Return | Move the trace position left on a statistical plot. |
| [$47B9](calls/47.md#s47B9) | [03:6933](rom.md#p036933) | `CMPBOXINFO` | Wilson | Return | Test whether the plot type uses box-plot information. |
| [$47BC](calls/47.md#s47BC) | [03:6980](rom.md#p036980) | `NEXTPLOT` | Wilson | Return | Select the next statistical plot. |
| [$47BF](calls/47.md#s47BF) | [03:6991](rom.md#p036991) | `PREVPLOT` | Wilson | Return | Select the preceding statistical plot. |
| [$47C2](calls/47.md#s47C2) | [03:69A0](rom.md#p0369A0) | `CLRPREVPLOT` | Wilson | Return | Discard the previous plot’s temporary stack entries according to plot type and restore its number. |
| [$47C5](calls/47.md#s47C5) | [03:69C6](rom.md#p0369C6) | `PUT_INDEX_LST` | Wilson | Return | Store an index in a list of element positions. |
| [$47C8](calls/47.md#s47C8) | [03:69DA](rom.md#p0369DA) | `GET_INDEX_LST` | Wilson | Return | Read an index from a list of element positions. |
| [$47CB](calls/47.md#s47CB) | [03:69F7](rom.md#p0369F7) | `HEAP_SORT` | Wilson | Return | Sort a list of element indices while leaving the source values in place. |
| [$47CE](calls/47.md#s47CE) | [03:6B0C](rom.md#p036B0C) | `StoGDB2` | TI, TI SDK, Wilson | Return | Save the graph database settings. |
| [$47D1](calls/47.md#s47D1) | [03:6C1F](rom.md#p036C1F) | `RclGDB2` | TI, TI SDK, Wilson | Return | Recall graph settings from a graph database. |
| [$47D4](calls/47.md#s47D4) | [03:6E1E](rom.md#p036E1E) | `CircCmd` | TI, TI SDK, Wilson | Return | Process the circle drawing command. |
| [$47D7](calls/47.md#s47D7) | [03:6EDD](rom.md#p036EDD) | `GrphCirc` | TI, TI SDK, Wilson | Return | Draw a circle on the graph. |
| [$47DA](calls/47.md#s47DA) | [03:6F8B](rom.md#p036F8B) | `Mov18B` | TI, TI SDK, Wilson | Return | Copy 18 consecutive bytes from the address in HL to the address in DE. |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | `DarkLine` | TI, TI SDK, WikiTI, Wilson | Return | Draw a dark line on the graph. |
| [$47E0](calls/47.md#s47E0) | [04:4029](rom.md#p044029) | `ILine` | TI, TI SDK, WikiTI, Wilson | Return | Draw a line using integer pixel coordinates. |
| [$47E3](calls/47.md#s47E3) | [04:4157](rom.md#p044157) | `IPoint` | TI, TI SDK, Wilson | Return | Apply the selected operation to one pixel at B,C. |
| [$47E6](calls/47.md#s47E6) | [04:431B](rom.md#p04431B) | `ProcessSlotPair` | Research | Return | Process a pair of adjacent values on the Floating Point Stack. The second operation depends on the result for the first value. |
| [$47E9](calls/47.md#s47E9) | [04:4329](rom.md#p044329) | `ProcessSlot` | Research | Return | Check whether the nine-byte value at HL needs processing. An existing mark skips the work. The numerical operation is still unidentified. |
| [$47EC](calls/47.md#s47EC) | [04:4343](rom.md#p044343) | `CheckTOP` | Wilson | Return | Check whether the pair of coordinates on top of the Floating Point Stack lies in the graph window. |
| [$47EF](calls/47.md#s47EF) | [04:434D](rom.md#p04434D) | `CheckXY` | Wilson | Return | Check the coordinates at DE and HL against the graph window. |
| [$47F2](calls/47.md#s47F2) | [04:438A](rom.md#p04438A) | `DarkPnt` | TI, TI SDK, Wilson | Return | Turn on the point specified by OP1 and OP2. |
| [$47F5](calls/47.md#s47F5) | [04:4391](rom.md#p044391) | `CPointS` | TI, TI SDK, Wilson | Return | Plot the point specified by the top two real values on the stack. |
| [$47F8](calls/47.md#s47F8) | [04:43B3](rom.md#p0443B3) | `WTOV` | Wilson | Return | Convert world coordinates to graph pixel positions. |
| [$47FB](calls/47.md#s47FB) | [04:43BF](rom.md#p0443BF) | `VtoWHLDE` | TI, TI SDK, Wilson | Return | Convert graph pixel positions to world coordinates. |
| [$47FE](calls/47.md#s47FE) | [04:43CD](rom.md#p0443CD) | `Xitof` | TI, TI SDK, Wilson | Return | Convert an integer horizontal position into a real X coordinate. |

<a id="q48"></a>
## $48xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4801](calls/48.md#s4801) | [04:441F](rom.md#p04441F) | `YftoI` | TI, TI SDK, Wilson | Return | Convert a real Y coordinate to its vertical graph position. |
| [$4804](calls/48.md#s4804) | [04:442B](rom.md#p04442B) | `XftoI` | TI, TI SDK, Wilson | Return | Convert a real X coordinate to its horizontal graph position. |
| [$4807](calls/48.md#s4807) | [04:44E4](rom.md#p0444E4) | `TraceOff` | Wilson | Return | Turn off graph tracing. |
| [$480A](calls/48.md#s480A) | [04:4543](rom.md#p044543) | `GrRedisp` | Wilson | Return | Request a refresh of the graph display. |
| [$480D](calls/48.md#s480D) | [04:4764](rom.md#p044764) | `GDISPTOKEN` | Wilson | Return | Update graph display state for the selected token. |
| [$4810](calls/48.md#s4810) | [04:47BC](rom.md#p0447BC) | `GRDECODA` | Wilson | Return | Prepare the coordinate readout for the current graph mode. |
| [$4813](calls/48.md#s4813) | [04:48BB](rom.md#p0448BB) | `LABCOOR` | Wilson | Return | Update the labels attached to the graph coordinates. |
| [$4816](calls/48.md#s4816) | [04:48BE](rom.md#p0448BE) | `COORDISP` | Wilson | Return | Display coordinates according to the active trace mode. |
| [$4819](calls/48.md#s4819) | [04:4D37](rom.md#p044D37) | `TMPEQUNOSRC` | Wilson | Return | Create a temporary equation without a source reference. |
| [$481C](calls/48.md#s481C) | [04:5B9D](rom.md#p045B9D) | `GRLABELS` | Wilson | Return | Draw the axis labels on the graph. |
| [$481F](calls/48.md#s481F) | [04:5BB7](rom.md#p045BB7) | `YPIXSET` | Wilson | Return | Convert OP1 to a vertical pixel and limit it to the visible graph rows. |
| [$4822](calls/48.md#s4822) | [04:5C0B](rom.md#p045C0B) | `XPIXSET` | Wilson | Return | Convert OP1 to a horizontal pixel and limit it to the visible graph columns. |
| [$4825](calls/48.md#s4825) | [04:5C59](rom.md#p045C59) | `COPYRNG` | Wilson | Return | Save all six graph range and scale values for Zoom Previous. |
| [$4828](calls/48.md#s4828) | [04:5C69](rom.md#p045C69) | `VALCUR` | Wilson | Return | Update the flags indicating whether the graph cursor is valid. |
| [$482B](calls/48.md#s482B) | [04:5CAD](rom.md#p045CAD) | `GRPUTAWAY` | Wilson | Return | Put away the graph screen before switching context. |
| [$482E](calls/48.md#s482E) | [04:5CDA](rom.md#p045CDA) | `RSTGFLAGS` | Wilson | Return | Restore graph display flags. |
| [$4831](calls/48.md#s4831) | [04:5D0E](rom.md#p045D0E) | `GRReset` | Wilson | Return | Reset both current and user-defined graph windows. |
| [$4834](calls/48.md#s4834) | [04:5D71](rom.md#p045D71) | `XYCENT` | Wilson | Return | Determine the center of the graph window. |
| [$4837](calls/48.md#s4837) | [03:6FFF](rom.md#p036FFF) | `ZOOMXYCMD` | Wilson | Return | Zoom the graph using separate horizontal and vertical factors. |
| [$483A](calls/48.md#s483A) | [04:5DC2](rom.md#p045DC2) | `CPTDELY` | Wilson | Return | Calculate the vertical distance represented by one pixel. |
| [$483D](calls/48.md#s483D) | [04:5E1F](rom.md#p045E1F) | `CPTDELX` | Wilson | Return | Calculate the horizontal distance represented by one pixel. |
| [$4840](calls/48.md#s4840) | [04:5E6A](rom.md#p045E6A) | `SetFuncM` | TI, TI SDK, Wilson | Return | Select function graphing mode. |
| [$4843](calls/48.md#s4843) | [04:5E78](rom.md#p045E78) | `SetSeqM` | TI, TI SDK, Wilson | Return | Select sequence graphing mode. |
| [$4846](calls/48.md#s4846) | [04:5E85](rom.md#p045E85) | `SetPolM` | TI, TI SDK, Wilson | Return | Select polar graphing mode. |
| [$4849](calls/48.md#s4849) | [04:5E92](rom.md#p045E92) | `SetParM` | TI, TI SDK, Wilson | Return | Select parametric graphing mode. |
| [$484C](calls/48.md#s484C) | [04:5E9F](rom.md#p045E9F) | `ZmInt` | TI, TI SDK, Wilson | Return | Set an integer grid centered at the supplied point. |
| [$484F](calls/48.md#s484F) | [04:5F18](rom.md#p045F18) | `ZmDecml` | TI, TI SDK, Wilson | Return | Set the decimal zoom window with a tenth of a unit per pixel. |
| [$4852](calls/48.md#s4852) | [04:5F45](rom.md#p045F45) | `ZmPrev` | TI, TI SDK, Wilson | Return | Exchange current and previous graph windows. |
| [$4855](calls/48.md#s4855) | [04:5F61](rom.md#p045F61) | `ZmUsr` | TI, TI SDK, Wilson | Return | Recall the saved user window and scales. |
| [$4858](calls/48.md#s4858) | [04:5FB5](rom.md#p045FB5) | `SETUZM` | Wilson | Return | Save the current range and scales as the user window. |
| [$485B](calls/48.md#s485B) | [04:5FB8](rom.md#p045FB8) | `ZmFit` | TI, TI SDK, Wilson | Return | Run the ZoomFit calculation for the selected graph. |
| [$485E](calls/48.md#s485E) | [04:602B](rom.md#p04602B) | `ZmSquare` | TI, TI SDK, Wilson | Return | Choose equal physical scales on both axes. |
| [$4861](calls/48.md#s4861) | [04:60A3](rom.md#p0460A3) | `ZmTrig` | TI, TI SDK, Wilson | Return | Set a trigonometric window appropriate to the angle mode. |
| [$4864](calls/48.md#s4864) | [04:60DB](rom.md#p0460DB) | `SetXMinMax` | Wilson | Return | Set the horizontal graph limits. |
| [$4867](calls/48.md#s4867) | [04:60F4](rom.md#p0460F4) | `ZooDefault` | TI, TI SDK, Wilson | Return | Apply the default graph window. |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | `GrBufCpy` | TI, TI SDK, WikiTI, Wilson | Return | Copy the graph buffer to the LCD. |
| [$486D](calls/48.md#s486D) | [04:61D7](rom.md#p0461D7) | `DRAWSPLITLINE` | Wilson | Return | Draw the divider between parts of a split screen. |
| [$4870](calls/48.md#s4870) | [04:6202](rom.md#p046202) | `RestoreDisp` | TI, TI SDK, Wilson | Return | Refresh the LCD from the saved display buffer. |
| [$4873](calls/48.md#s4873) | [04:6251](rom.md#p046251) | `FNDDB` | Wilson | Return | Search the graph database for an equation. |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | `AllEq` | TI, TI SDK, Wilson | Return | Scan the graph equations. |
| [$4879](calls/48.md#s4879) | [04:6263](rom.md#p046263) | `fndallseleq` | Wilson | Return | Find the equations selected for graphing. |
| [$487C](calls/48.md#s487C) | [04:63D4](rom.md#p0463D4) | `NEXTEQ` | Wilson | Return | Find the next graph equation. |
| [$487F](calls/48.md#s487F) | [04:63D8](rom.md#p0463D8) | `PREVEQ` | Wilson | Return | Find the previous graph equation. |
| [$4882](calls/48.md#s4882) | [04:6490](rom.md#p046490) | `BLINKGCUR` | Wilson | Return | Update the blinking graph cursor. |
| [$4885](calls/48.md#s4885) | [04:64B9](rom.md#p0464B9) | `NBCURSOR` | Wilson | Return | Manage the nonblinking graph cursor. |
| [$4888](calls/48.md#s4888) | [04:65E2](rom.md#p0465E2) | `STATMARK` | Wilson | Return | Select the mark used to draw a statistical data point. |
| [$488B](calls/48.md#s488B) | [04:6683](rom.md#p046683) | `CHKTEXTCURS` | Wilson | Return | Check the graph text cursor state. |
| [$488E](calls/48.md#s488E) | [04:678B](rom.md#p04678B) | `Regraph` | TI, TI SDK, Wilson | Return | Redraw the graph using the current graph settings. |
| [$4891](calls/48.md#s4891) | [04:69D3](rom.md#p0469D3) | `DOREFFLAGS02` | Wilson | Return | Mark graph-window values for recalculation. |
| [$4894](calls/48.md#s4894) | [04:717D](rom.md#p04717D) | `INITNSEQ` | Wilson | Return | Initialize the sequence index when the sequence flag permits it. |
| [$4897](calls/48.md#s4897) | [04:71A7](rom.md#p0471A7) | `YRES` | Wilson | Return | Process a graph point at the current graph resolution. |
| [$489A](calls/48.md#s489A) | [04:756B](rom.md#p04756B) | `Ceiling` | Wilson | Return | Round a real up to the smallest integer at least as large. |
| [$489D](calls/48.md#s489D) | [04:7671](rom.md#p047671) | `PutXY` | WikiTI, Wilson | Return | Display the X and Y coordinate values. |
| [$48A0](calls/48.md#s48A0) | [04:7821](rom.md#p047821) | `PUTEQUNO` | Wilson | Return | Display an equation number for the current graph mode. |
| [$48A3](calls/48.md#s48A3) | [04:7AD5](rom.md#p047AD5) | `PDspGrph` | TI, TI SDK, Wilson | Return | Copy the saved graph image onto the display. |
| [$48A6](calls/48.md#s48A6) | [04:7B0F](rom.md#p047B0F) | `HorizCmd` | TI, TI SDK, Wilson | Return | Draw a horizontal graph line. |
| [$48A9](calls/48.md#s48A9) | [04:7B26](rom.md#p047B26) | `VertCmd` | TI, TI SDK, Wilson | Return | Draw a vertical graph line. |
| [$48AC](calls/48.md#s48AC) | [04:7B3B](rom.md#p047B3B) | `LineCmd` | TI, TI SDK, Wilson | Return | Process a command to draw a line between two points. |
| [$48AF](calls/48.md#s48AF) | [04:7B4D](rom.md#p047B4D) | `UnLineCmd` | TI, TI SDK, Wilson | Return | Erase a line between two points. |
| [$48B2](calls/48.md#s48B2) | [04:7B83](rom.md#p047B83) | `PointCmd` | TI, TI SDK, Wilson | Return | Process a point drawing command. |
| [$48B5](calls/48.md#s48B5) | [04:7BB8](rom.md#p047BB8) | `PixelTest` | TI, TI SDK, Wilson | Return | Read the current state of a pixel. |
| [$48B8](calls/48.md#s48B8) | [04:7BBD](rom.md#p047BBD) | `PixelCmd` | Wilson | Return | Set, erase or invert a pixel according to the requested operation. |
| [$48BB](calls/48.md#s48BB) | [04:7C14](rom.md#p047C14) | `TanLnF` | TI, TI SDK, Wilson | Return | Draw the tangent to the selected equation at the point given by X and OP1. The equation supplies the slope. |
| [$48BE](calls/48.md#s48BE) | [04:7D37](rom.md#p047D37) | `DRAWCMD_INIT` | Wilson | Return | Initialize drawing flags, workspace and the starting X coordinate. |
| [$48C1](calls/48.md#s48C1) | [04:7D5C](rom.md#p047D5C) | `DrawCmd` | TI, TI SDK, Wilson | Return | Evaluate the supplied function across the graph window and plot its values. |
| [$48C4](calls/48.md#s48C4) | [04:7DB9](rom.md#p047DB9) | `SHADECMD` | Wilson | Return | Shade the region between two functions over the specified interval. |
| [$48C7](calls/48.md#s48C7) | [04:7F36](rom.md#p047F36) | `InvCmd` | TI, TI SDK, Wilson | Return | Begin drawing the inverse of a function. The interruption path is tested. |
| [$48CA](calls/48.md#s48CA) | [07:713A](rom.md#p07713A) | `STATSHADE` | Wilson | Return | Prepare statistical shading. The tested interruption occurs before drawing. |
| [$48CD](calls/48.md#s48CD) | [05:456A](rom.md#p05456A) | `dspmattable` | Wilson | Return | Display a matrix in the table editor. |
| [$48D0](calls/48.md#s48D0) | [05:5285](rom.md#p055285) | `dsplsts` | Wilson | Return | Display the list columns in the statistical editor. |
| [$48D3](calls/48.md#s48D3) | [05:5687](rom.md#p055687) | `CloseEditBuf` | TI, TI SDK | Return | Close the edit buffer and return its unused gap to available RAM. |
| [$48D6](calls/48.md#s48D6) | [05:58C6](rom.md#p0558C6) | `parseEditBuf` | Wilson | Return | Finish editing the temporary equation named @ and evaluate the expression the user entered. |
| [$48D9](calls/48.md#s48D9) | [05:5AFB](rom.md#p055AFB) | `PutSM` | WikiTI | Return | Copy a message into the text shadow for display. |
| [$48DC](calls/48.md#s48DC) | [05:5B77](rom.md#p055B77) | `DspCurTbl` | Wilson | Return | Display the current table with the selected cursor position. |
| [$48DF](calls/48.md#s48DF) | [05:5BB1](rom.md#p055BB1) | `DSPGRTBL` | Wilson | Return | Prepare the graph table and its screen offsets. |
| [$48E2](calls/48.md#s48E2) | [05:5C3C](rom.md#p055C3C) | `zeroTemplate` | Wilson | Return | Clear the thirteen-byte table template. |
| [$48E5](calls/48.md#s48E5) | [05:6214](rom.md#p056214) | `settblrefs` | Wilson | Return | Mark table references for reevaluation. |
| [$48E8](calls/48.md#s48E8) | [05:6368](rom.md#p056368) | `dispTblBot` | Wilson | Return | Draw the bottom line of the table for the selected equation. |
| [$48EB](calls/48.md#s48EB) | [05:64A5](rom.md#p0564A5) | `DispTblTop` | Wilson | Return | Draw the table header with its independent variable. |
| [$48EE](calls/48.md#s48EE) | [05:66EA](rom.md#p0566EA) | `dispTblbody` | Wilson | Return | Display table cells and restore the working pointers. |
| [$48F1](calls/48.md#s48F1) | [05:6BA7](rom.md#p056BA7) | `VPUTBLANK` | Wilson | Return | Advance the small-font pen by a blank space. |
| [$48F4](calls/48.md#s48F4) | [05:6E39](rom.md#p056E39) | `TBLTRACE` | Wilson | Return | Prepare the selected plot for table tracing. |
| [$48F7](calls/48.md#s48F7) | [05:70A9](rom.md#p0570A9) | `dispListNameY` | Wilson | Return | Display the list name selected by the byte at HL. |
| [$48FA](calls/48.md#s48FA) | [05:7403](rom.md#p057403) | `CurNameLength` | Wilson | Return | Measure the current variable name up to the name limit. |
| [$48FD](calls/48.md#s48FD) | [05:7482](rom.md#p057482) | `NameToBuf` | Wilson | Return | Convert a list identifier or text name to buffer form. |

<a id="q49"></a>
## $49xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4900](calls/49.md#s4900) | [06:487F](rom.md#p06487F) | `jpromptcursor` | Wilson | Return | Position the cursor for a prompt. |
| [$4903](calls/49.md#s4903) | [06:4344](rom.md#p064344) | `BufLeft` | Wilson | Return | Move the edit gap left across one token. |
| [$4906](calls/49.md#s4906) | [06:4378](rom.md#p064378) | `BufRight` | Wilson | Return | Move the edit gap right across one token. |
| [$4909](calls/49.md#s4909) | [06:43A1](rom.md#p0643A1) | `bufInsert` | Wilson | Return | Insert a token at the edit position. |
| [$490C](calls/49.md#s490C) | [06:43BE](rom.md#p0643BE) | `bufQueueChar` | Wilson | Return | Append a character to the editor’s queue. |
| [$490F](calls/49.md#s490F) | [06:43F4](rom.md#p0643F4) | `BufReplace` | Wilson | Return | Replace the token at the cursor. |
| [$4912](calls/49.md#s4912) | [06:4443](rom.md#p064443) | `BufDelete` | Wilson | Return | Delete the next token by advancing the start of the text after the gap. |
| [$4915](calls/49.md#s4915) | [06:445C](rom.md#p06445C) | `BUFPEEK` | Wilson | Return | Read a token into DE without deleting it. |
| [$4918](calls/49.md#s4918) | [06:445F](rom.md#p06445F) | `BUFPEEK1` | Wilson | Return | Read a token into DE from the edit buffer. See also BUFPEEK at $4915. |
| [$491B](calls/49.md#s491B) | [06:4463](rom.md#p064463) | `BUFPEEK2` | Wilson | Return | Read the token at the supplied position into DE. |
| [$491E](calls/49.md#s491E) | [06:4467](rom.md#p064467) | `BUFPEEK3` | Wilson | Return | Complete a token read and indicate a two-byte token in carry. |
| [$4921](calls/49.md#s4921) | [06:4477](rom.md#p064477) | `BufToBtm` | Wilson | Return | Move the editing position to the end of the buffer. |
| [$4924](calls/49.md#s4924) | [06:4492](rom.md#p064492) | `setupEditEqu` | Wilson | Return | Open an equation for editing. |
| [$4927](calls/49.md#s4927) | [06:449C](rom.md#p06449C) | `BufToTop` | Wilson | Return | Move the editing position to the beginning of the buffer. |
| [$492A](calls/49.md#s492A) | [06:44BE](rom.md#p0644BE) | `isEditFull` | Wilson | Return | Test whether the edit gap is full. |
| [$492D](calls/49.md#s492D) | [00:1982](rom.md#p001982) | `IsEditEmpty` | TI, TI SDK, Wilson | Return | Test whether the edit buffer contains any text. |
| [$4930](calls/49.md#s4930) | [00:1986](rom.md#p001986) | `IsAtTop` | Wilson | Return | Check whether the cursor is at the beginning of the edit buffer. |
| [$4933](calls/49.md#s4933) | [00:198F](rom.md#p00198F) | `IsAtBtm` | Wilson | Return | Check whether the cursor is at the end of the edit buffer. |
| [$4936](calls/49.md#s4936) | [06:44C8](rom.md#p0644C8) | `BufClear` | Wilson | Return | Make the edit buffer empty by expanding its gap to the whole buffer. |
| [$4939](calls/49.md#s4939) | [06:44D5](rom.md#p0644D5) | `JcursorFirst` | Wilson | Return | Move to the first editing position and update the display. |
| [$493C](calls/49.md#s493C) | [06:44EB](rom.md#p0644EB) | `JcursorLast` | Wilson | Return | Move to the last editing position and update the display. |
| [$493F](calls/49.md#s493F) | [06:44FD](rom.md#p0644FD) | `CursorLeft` | Wilson | Return | Move the text cursor left one editing position. |
| [$4942](calls/49.md#s4942) | [06:453B](rom.md#p06453B) | `cursorRight` | Wilson | Return | Move the text cursor right one editing position. |
| [$4945](calls/49.md#s4945) | [06:45A8](rom.md#p0645A8) | `cursorUp` | Wilson | Return | Move up one line in the edit buffer. In a 16-column field, Up moved the gap back 16 positions or stopped at editTop. HL returned the cursor. |
| [$4948](calls/49.md#s4948) | [06:45F4](rom.md#p0645F4) | `CursorDown` | Wilson | Return | Move the text cursor to the line below. |
| [$494B](calls/49.md#s494B) | [06:4656](rom.md#p064656) | `cursorToOffset` | Wilson | Return | Move the cursor to a specified offset in the text. |
| [$494E](calls/49.md#s494E) | [06:4671](rom.md#p064671) | `InsDisp` | Wilson | Return | Insert a token and display the changed text. |
| [$4951](calls/49.md#s4951) | [06:46DE](rom.md#p0646DE) | `FDISPBOL1` | Wilson | Return | Redraw from the start of the edit line using the entry paired with FDISPBOL at $4954. |
| [$4954](calls/49.md#s4954) | [06:46FC](rom.md#p0646FC) | `FDISPBOL` | Wilson | Return | Redraw the current edit line from its beginning. |
| [$4957](calls/49.md#s4957) | [06:4795](rom.md#p064795) | `DispEOW` | WikiTI, Wilson | Return | Display the remainder of the editing window. |
| [$495A](calls/49.md#s495A) | [06:47D1](rom.md#p0647D1) | `DispHead` | WikiTI, Wilson | Return | Display the text before the edit gap. |
| [$495D](calls/49.md#s495D) | [06:47DA](rom.md#p0647DA) | `DispTail` | WikiTI, Wilson | Return | Display the text after the edit gap. |
| [$4960](calls/49.md#s4960) | [06:47E3](rom.md#p0647E3) | `PutTokString` | TI, TI SDK, Wilson | Return | Display the characters represented by calculator tokens. |
| [$4963](calls/49.md#s4963) | [06:47F4](rom.md#p0647F4) | `setupEditCmd` | Wilson | Return | Set up the command-line edit buffer. |
| [$4966](calls/49.md#s4966) | [06:4825](rom.md#p064825) | `setEmptyEditEqu` | Wilson | Return | Set up an empty equation for editing. |
| [$4969](calls/49.md#s4969) | [06:4826](rom.md#p064826) | `SetEmptyEditPtr` | Wilson | Return | Initialize the buffer pointers for an empty field. |
| [$496C](calls/49.md#s496C) | [06:4844](rom.md#p064844) | `CloseEditEqu` | TI, TI SDK, Wilson | Return | Close an equation and commit its edited tokens. |
| [$496F](calls/49.md#s496F) | [06:4871](rom.md#p064871) | `GetPrevTok` | Wilson | Return | Read the preceding calculator token. For a single digit, HL moved back one byte and DE returned that digit’s token. |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | `GetKey` | TI, TI SDK, WikiTI | Return | Wait for and return a processed key code in A. |
| [$4975](calls/49.md#s4975) | [06:4CA0](rom.md#p064CA0) | `canIndic` | Wilson | Return | Cancel the active display indicator. |
| [$4978](calls/49.md#s4978) | [06:4D0E](rom.md#p064D0E) | `LCD_DRIVERON` | TI, Wilson | Return | Turn on the LCD driver using the saved display setting. |
| [$497B](calls/49.md#s497B) | [06:4D7B](rom.md#p064D7B) | `DFMIN2` | Wilson | Return | Minimize an expression over an interval and return the estimated minimizing argument in OP1. |
| [$497E](calls/49.md#s497E) | [06:50E5](rom.md#p0650E5) | `FormDisp` | WikiTI | Return | Convert the number in OP1 to a display string. |
| [$4981](calls/49.md#s4981) | [06:52C2](rom.md#p0652C2) | `formMatrix` | Wilson | Return | Update matrix formatting and the selected element position. |
| [$4984](calls/49.md#s4984) | [06:52E1](rom.md#p0652E1) | `wscrollLeft` | Wilson | Return | Scroll the formatted view left if scrolling is enabled. |
| [$4987](calls/49.md#s4987) | [06:52EF](rom.md#p0652EF) | `wscrollUp` | Wilson | Return | Scroll the formatted view up if scrolling is enabled. |
| [$498A](calls/49.md#s498A) | [06:52FD](rom.md#p0652FD) | `wscrollDown` | Wilson | Return | Scroll the formatted view down if scrolling is enabled. |
| [$498D](calls/49.md#s498D) | [06:530B](rom.md#p06530B) | `wscrollRight` | Wilson | Return | Scroll the formatted view right if scrolling is enabled. |
| [$4990](calls/49.md#s4990) | [06:5572](rom.md#p065572) | `FormEReal` | TI, TI SDK, Wilson | Return | Format a real number into display characters. |
| [$4993](calls/49.md#s4993) | [06:558E](rom.md#p06558E) | `formERealTOK` | Wilson | Return | Format a real number as calculator tokens for editing. |
| [$4996](calls/49.md#s4996) | [06:57EE](rom.md#p0657EE) | `FormDCplx` | TI, TI SDK, Wilson | Return | Format both components of a complex number for display. |
| [$4999](calls/49.md#s4999) | [06:58EA](rom.md#p0658EA) | `FormReal` | TI, TI SDK, Wilson | Return | Format a real value from OP1 into OP3 for a specified width. |
| [$499C](calls/49.md#s499C) | [06:5BC2](rom.md#p065BC2) | `formScrollUp` | Wilson | Return | Update the numeric formatting state for an upward scroll. |
| [$499F](calls/49.md#s499F) | [06:5C88](rom.md#p065C88) | `setwinabove` | Wilson | Return | Set the vertical offset of the window above the current position. |
| [$49A2](calls/49.md#s49A2) | [06:5D04](rom.md#p065D04) | `disarmScroll` | Wilson | Return | Disable scrolling and reset its flags. |
| [$49A5](calls/49.md#s49A5) | [06:5D29](rom.md#p065D29) | `OP1toEdit` | WikiTI, Wilson | Return | Replace the edit buffer with decimal tokens representing OP1. |
| [$49A8](calls/49.md#s49A8) | [06:5D61](rom.md#p065D61) | `MinToEdit` | Wilson | Return | Write the two interval endpoints into the edit buffer as a list. |
| [$49AB](calls/49.md#s49AB) | [06:5DB4](rom.md#p065DB4) | `rclVarToEdit` | Wilson | Return | Recall the named variable’s tokens into the edit buffer. |
| [$49AE](calls/49.md#s49AE) | [06:5DB7](rom.md#p065DB7) | `rclVarToEditPtR` | Wilson | Return | Replace the edit text with the variable data addressed by DE. |
| [$49B1](calls/49.md#s49B1) | [06:5DD0](rom.md#p065DD0) | `RCLENTRYTOEDIT` | Wilson | Return | Replace the edit text with an entry addressed by HL. |
| [$49B4](calls/49.md#s49B4) | [06:5DEE](rom.md#p065DEE) | `rclToQueue` | Wilson | Return | Append recalled tokens to the edit queue. |
| [$49B7](calls/49.md#s49B7) | [06:5F49](rom.md#p065F49) | `FORMTOTOK` | Wilson | Return | Convert formatted punctuation into calculator tokens. |
| [$49BA](calls/49.md#s49BA) | [06:5F9D](rom.md#p065F9D) | `DISP_INTERVAL` | Wilson | Return | Display two real numbers as an interval. |
| [$49BD](calls/49.md#s49BD) | [06:5FCA](rom.md#p065FCA) | `DisplstName` | Wilson | Return | Display a list name. |
| [$49C0](calls/49.md#s49C0) | [06:5FFF](rom.md#p065FFF) | `dispSLstNameHL` | Wilson | Return | Prepare a custom list name from HL for display. |
| [$49C3](calls/49.md#s49C3) | [06:6F50](rom.md#p066F50) | `EditEqu` | Wilson | Return | Open the selected equation field for editing. |
| [$49C6](calls/49.md#s49C6) | [06:6F7A](rom.md#p066F7A) | `closeEquField` | Wilson | Return | Commit the field and close its editor. |
| [$49C9](calls/49.md#s49C9) | [06:6F81](rom.md#p066F81) | `AutoSelect` | Wilson | Return | Select the equation for graphing after editing. |
| [$49CC](calls/49.md#s49CC) | [06:7122](rom.md#p067122) | `DISPYEOS` | Wilson | Return | Clear the text shadow from the cursor through the end of the screen. |
| [$49CF](calls/49.md#s49CF) | [06:7191](rom.md#p067191) | `dispNumEOS` | Wilson | Return | Clear the text shadow from the next row through the end of the screen. |
| [$49D2](calls/49.md#s49D2) | [06:71EC](rom.md#p0671EC) | `GetEndVar` | WikiTI | Return | Find the first token and the address just past the variable’s data. |
| [$49D5](calls/49.md#s49D5) | [06:71FC](rom.md#p0671FC) | `DispForward` | WikiTI, Wilson | Return | Display tokens forward from DE to the exclusive end in HL. |
| [$49D8](calls/49.md#s49D8) | [06:72A7](rom.md#p0672A7) | `DispYPrompt2` | Wilson | Return | Print an equation prompt such as Y₁=. |
| [$49DB](calls/49.md#s49DB) | [06:72E3](rom.md#p0672E3) | `stringwidth` | Wilson | Return | Measure the display width of a token sequence. |
| [$49DE](calls/49.md#s49DE) | [07:6EB8](rom.md#p076EB8) | `DispErrorScreen` | WikiTI | Return | Display the calculator’s error message for the error number. |
| [$49E1](calls/49.md#s49E1) | [07:710D](rom.md#p07710D) | `POPCX` | Wilson | Return | Restore the previous application context. |
| [$49E4](calls/49.md#s49E4) | [07:7133](rom.md#p077133) | `loadnoeentry` | Wilson | Return | Install the default error entry point. |
| [$49E7](calls/49.md#s49E7) | [06:7481](rom.md#p067481) | `SaveScreen` | Wilson | Return | Save the screen flags for a later context change. |
| [$49EA](calls/49.md#s49EA) | [06:7499](rom.md#p067499) | `RETSCREEN` | Wilson | Return | Restore the saved screen flags. |
| [$49ED](calls/49.md#s49ED) | [06:74C3](rom.md#p0674C3) | `RetScreenErr` | Wilson | Return | Restore the screen flags on the error path. |
| [$49F0](calls/49.md#s49F0) | [00:183A](rom.md#p00183A) | `CheckSplitFlag` | TI, TI SDK, WikiTI, Wilson | Return | Check whether split-screen mode is active and not overridden. |
| [$49F3](calls/49.md#s49F3) | [06:762A](rom.md#p06762A) | `SolveRedisp` | Wilson | Return | Redraw the solver choices and restore the cursor. |
| [$49F6](calls/49.md#s49F6) | [06:763C](rom.md#p06763C) | `SolveDisp` | Wilson | Return | Draw the solver choices on the bottom row. |
| [$49F9](calls/49.md#s49F9) | [06:77E7](rom.md#p0677E7) | `itemName` | Wilson | Return | Find the name of a selected mode item. |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | `SetNorm_Vals` | TI, TI SDK, Wilson | Return | Set the display layout for a full-height screen. |
| [$49FF](calls/49.md#s49FF) | [06:7E5E](rom.md#p067E5E) | `SetYOffset` | WikiTI | Return | Set vertical offsets and limits for the reduced display. |

<a id="q4A"></a>
## $4Axx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4A02](calls/4A.md#s4A02) | [07:4474](rom.md#p074474) | `ConvKeyToTok` | WikiTI, Wilson | Return | Translate a key code into a calculator token, consulting keyExtend for extended keys. |
| [$4A05](calls/4A.md#s4A05) | [07:44AF](rom.md#p0744AF) | `KeyFCIndexToToken` | Research | Return | Convert an extended key code from the $FC group to the token the editor should insert. Supply the extension byte in A. |
| [$4A08](calls/4A.md#s4A08) | [07:44B7](rom.md#p0744B7) | `KeyFEIndexToToken` | Research | Return | Convert an extended key code from the $FE group to a token. Supply the extension byte in A. |
| [$4A0B](calls/4A.md#s4A0B) | [07:44CF](rom.md#p0744CF) | `TokToKey` | WikiTI, Wilson | Return | Translate the token in DE to a key code in A. For example, abs( ($00B2) returns A = $FE with $09 in keyExtend ($8446). Catalog Help saw $5F in C. |
| [$4A0E](calls/4A.md#s4A0E) | [1C:4068](rom.md#p1C4068) | `SendSkipExitPacket` | WikiTI | Return | Send a skip or exit packet with the supplied reason. |
| [$4A11](calls/4A.md#s4A11) | [1C:4EC9](rom.md#p1C4EC9) | `GetVarCmd` | WikiTI | Return | Request a named variable from a connected device. |
| [$4A14](calls/4A.md#s4A14) | [1C:4F9D](rom.md#p1C4F9D) | `SendVarCmd` | TI, TI SDK, WikiTI, Wilson | Return | Respond to a variable request from another device. |
| [$4A17](calls/4A.md#s4A17) | [1C:4FC3](rom.md#p1C4FC3) | `SendScreenshot` | WikiTI | Return | Negotiate a screenshot transfer and send the display data. |
| [$4A1A](calls/4A.md#s4A1A) | [1C:500B](rom.md#p1C500B) | `keyscnlnk` | WikiTI, Wilson | Return | Poll the link lines while scanning for key activity. |
| [$4A1D](calls/4A.md#s4A1D) | [1C:5A9F](rom.md#p1C5A9F) | `DeselectAllVars` | WikiTI | Return | Clear the selection bits on variables in the Symbol Table. |
| [$4A20](calls/4A.md#s4A20) | [07:7625](rom.md#p077625) | `DelRes` | TI, TI SDK, Wilson | Return | Remove the reserved object used by the current operation. |
| [$4A23](calls/4A.md#s4A23) | [07:4D7C](rom.md#p074D7C) | `ConvLcToLr` | TI, TI SDK, WikiTI, Wilson | Return | Convert a complex list to a real list. |
| [$4A26](calls/4A.md#s4A26) | [07:4DB8](rom.md#p074DB8) | `RedimMat` | TI, TI SDK, Wilson | Return | Resize a matrix while retaining the overlapping cells. Removed cells return nine bytes each to available RAM. |
| [$4A29](calls/4A.md#s4A29) | [07:4F6B](rom.md#p074F6B) | `IncLstSize` | TI, TI SDK, Wilson | Return | Increase the number of elements in a list. |
| [$4A2C](calls/4A.md#s4A2C) | [07:4F7E](rom.md#p074F7E) | `InsertList` | TI, TI SDK, Wilson | Return | Make room for an element at a selected list position. |
| [$4A2F](calls/4A.md#s4A2F) | [07:4FBA](rom.md#p074FBA) | `DelListEl` | TI, TI SDK | Return | Remove one list element and close the gap. |
| [$4A32](calls/4A.md#s4A32) | [07:4FE2](rom.md#p074FE2) | `EditProg` | TI, TI SDK, Wilson | Return | Open a program in the editor. |
| [$4A35](calls/4A.md#s4A35) | [07:5027](rom.md#p075027) | `CloseProg` | TI, TI SDK, Wilson | Return | Close the program editor and save the text. |
| [$4A38](calls/4A.md#s4A38) | [07:504B](rom.md#p07504B) | `ClrGraphRef` | TI, TI SDK, Wilson | Return | Clear the graph reference state. |
| [$4A3B](calls/4A.md#s4A3B) | [07:505F](rom.md#p07505F) | `FixTempCnt` | TI, TI SDK, Wilson | Return | Correct the temporary-object count. |
| [$4A3E](calls/4A.md#s4A3E) | [07:5092](rom.md#p075092) | `SAVEDATA` | Wilson | Return | Save a copy of the named data before editing. |
| [$4A41](calls/4A.md#s4A41) | [07:50F3](rom.md#p0750F3) | `RESTOREDATA` | Wilson | Return | Restore previously saved variable data if a copy exists. |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | `FindAlphaUp` | TI, TI SDK, Wilson | Return | Search the Symbol Table in ascending name order. |
| [$4A47](calls/4A.md#s4A47) | [07:512B](rom.md#p07512B) | `FindAlphaDn` | TI, TI SDK, Wilson | Return | Search the Symbol Table in descending name order. |
| [$4A4A](calls/4A.md#s4A4A) | [07:5231](rom.md#p075231) | `CmpSyms` | TI, TI SDK, Wilson | Return | Compare two equal-length symbol names from their last bytes. `ABC` and `ABB` are example strings. The first subtraction borrows, so even the two equal pairs fail the zero test. Use C equal to the original length to detect equality. See the byte-by-byte example. |
| [$4A4D](calls/4A.md#s4A4D) | [07:52DA](rom.md#p0752DA) | `CREATETEMP` | Wilson | Return | Create a temporary object for an intermediate result. |
| [$4A50](calls/4A.md#s4A50) | [07:534B](rom.md#p07534B) | `CleanAll` | TI, TI SDK, Wilson | Return | Remove temporary objects and make their RAM reusable. |
| [$4A53](calls/4A.md#s4A53) | [07:53C8](rom.md#p0753C8) | `MoveToNextSym` | WikiTI, Wilson | Return | Advance to the next entry in the variable-length Symbol Table. |
| [$4A56](calls/4A.md#s4A56) | [07:53E4](rom.md#p0753E4) | `ConvLrToLc` | TI, TI SDK, Wilson | Return | Expand each real list element to a complex value with zero imaginary part. |
| [$4A59](calls/4A.md#s4A59) | [07:545B](rom.md#p07545B) | `TblScreenDn` | Wilson | Return | Scroll the table display down. |
| [$4A5C](calls/4A.md#s4A5C) | [07:546C](rom.md#p07546C) | `TblScreenUp` | Wilson | Return | Scroll the table display up. |
| [$4A5F](calls/4A.md#s4A5F) | [07:5491](rom.md#p075491) | `SCREENUP` | Wilson | Return | Scroll the screen contents upward. |
| [$4A62](calls/4A.md#s4A62) | [07:54BD](rom.md#p0754BD) | `ScreenUpDown` | Wilson | Return | Move rows in the requested vertical direction. |
| [$4A65](calls/4A.md#s4A65) | [07:598E](rom.md#p07598E) | `ZIfRclHandler` | WikiTI | Return | Test whether the recall handler is active. |
| [$4A68](calls/4A.md#s4A68) | [07:5998](rom.md#p075998) | `ZIfRclkApp` | WikiTI | Return | Test the recall key’s application context. |
| [$4A6B](calls/4A.md#s4A6B) | [07:5BD7](rom.md#p075BD7) | `RclKey` | WikiTI | Return | Open the recall prompt at the bottom of the screen. |
| [$4A6E](calls/4A.md#s4A6E) | [07:5BDB](rom.md#p075BDB) | `RCLREGEQ_CALL` | Wilson | Return | Start recalling the saved regression equation. |
| [$4A71](calls/4A.md#s4A71) | [07:5C80](rom.md#p075C80) | `RclRegEq` | WikiTI | Return | Recall the saved regression equation. |
| [$4A74](calls/4A.md#s4A74) | [07:5C80](rom.md#p075C80) | `initNamePrompt` | Wilson | Return | Initialize the prompt for a variable name. |
| [$4A77](calls/4A.md#s4A77) | [07:5D13](rom.md#p075D13) | `NamePrompt2` | Wilson | Return | Continue accepting a name in the prompt. |
| [$4A7A](calls/4A.md#s4A7A) | [07:5D16](rom.md#p075D16) | `CATALOGCHK` | Wilson | Return | Check the current CATALOG selection. |
| [$4A7D](calls/4A.md#s4A7D) | [07:5D4E](rom.md#p075D4E) | `CatalogChk` | WikiTI | Return | Check the state of CATALOG. This is a second entry alongside $4A7A. |
| [$4A80](calls/4A.md#s4A80) | [07:60CF](rom.md#p0760CF) | `QUAD` | Wilson | Return | Finish the current line of text. At the last column, the test wrapped to the next line. |
| [$4A83](calls/4A.md#s4A83) | [07:67C7](rom.md#p0767C7) | `GRAPHQUAD` | Wilson | Return | Numerically integrate the supplied expression between the two bounds and put the result in OP1. |
| [$4A86](calls/4A.md#s4A86) | [07:6C23](rom.md#p076C23) | `BC2NOREAL` | Wilson | Return | Evaluate a definite integral on the graph screen. In the tested function graph, the lower limit comes from the stack and the upper limit is the current X. |
| [$4A89](calls/4A.md#s4A89) | [18:429E](rom.md#p18429E) | `RequireTwoRealStackValues` | Research | Return | Require two TI Real operands at the top of the Floating Point Stack before continuing a calculation. |
| [$4A8C](calls/4A.md#s4A8C) | [18:42A0](rom.md#p1842A0) | `ErrNonReal` | TI, TI SDK, Wilson | Return | Check a sequence of floating-point operands for a non-real value. |
| [$4A8F](calls/4A.md#s4A8F) | [18:50B3](rom.md#p1850B3) | `DisplayEquSmall` | WikiTI | Return | Display equation tokens in the small font. |
| [$4A92](calls/4A.md#s4A92) | [18:5883](rom.md#p185883) | `FORSEQINIT` | Wilson | Return | Initialize the sequence evaluation state. |
| [$4A95](calls/4A.md#s4A95) | [18:58A2](rom.md#p1858A2) | `GRPHPARS` | Wilson | Return | Evaluate a graph equation with a saved parser context. |
| [$4A98](calls/4A.md#s4A98) | [18:58A8](rom.md#p1858A8) | `PLOTPARS` | Wilson | Return | Evaluate a plot expression. |
| [$4A9B](calls/4A.md#s4A9B) | [18:5932](rom.md#p185932) | `ParseInp` | TI, TI SDK, Wilson | Return | Parse the input expression and return its value in OP1. |
| [$4A9E](calls/4A.md#s4A9E) | [18:593D](rom.md#p18593D) | `PARSEOFF` | Wilson | Return | Set the parser’s position relative to the expression start. |
| [$4AA1](calls/4A.md#s4AA1) | [18:5A7A](rom.md#p185A7A) | `PARSESCAN` | Wilson | Return | Scan through the current equation and restore the stacks. |
| [$4AA4](calls/4A.md#s4AA4) | [18:5A83](rom.md#p185A83) | `GETPARSE` | Wilson | Return | Restore a saved expression and its position from the two OS stacks. |
| [$4AA7](calls/4A.md#s4AA7) | [18:5AB3](rom.md#p185AB3) | `SAVEPARSE` | Wilson | Return | Save the nine-byte source name on the Floating Point Stack and the cursor offset on the Operator Stack. |
| [$4AAA](calls/4A.md#s4AAA) | [18:5B08](rom.md#p185B08) | `InitPFlgs` | Wilson | Return | Reset parser status flags before evaluation. |
| [$4AAD](calls/4A.md#s4AAD) | [18:5BE1](rom.md#p185BE1) | `CKENDLINERR` | Wilson | Return | Check for an unexpected end of the input line. |
| [$4AB0](calls/4A.md#s4AB0) | [18:5CAB](rom.md#p185CAB) | `OP2Set60` | TI, TI SDK, Wilson | Return | Put the number 60 in OP2 in TI floating-point format. |
| [$4AB3](calls/4A.md#s4AB3) | [18:6039](rom.md#p186039) | `GETSTATPTR` | Wilson | Return | Find the address of a statistics result. |
| [$4AB6](calls/4A.md#s4AB6) | [18:603F](rom.md#p18603F) | `CMP_STATPTR` | Wilson | Return | Compare the current pointer with the statistics data location. |
| [$4AB9](calls/4A.md#s4AB9) | [18:604D](rom.md#p18604D) | `VARSYSADR` | Wilson | Return | Resolve a system variable to its address. |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | `StoSysTok` | TI, TI SDK, Wilson | Return | Store a value in the system variable selected by its token. |
| [$4ABF](calls/4A.md#s4ABF) | [18:60FF](rom.md#p1860FF) | `StoAns` | TI, TI SDK, Wilson | Return | Store the current result as Ans. |
| [$4AC2](calls/4A.md#s4AC2) | [18:610F](rom.md#p18610F) | `StoTheta` | TI, TI SDK, Wilson | Return | Store the value in θ. |
| [$4AC5](calls/4A.md#s4AC5) | [18:6117](rom.md#p186117) | `StoR` | TI, TI SDK, Wilson | Return | Store the value in R. |
| [$4AC8](calls/4A.md#s4AC8) | [18:611F](rom.md#p18611F) | `StoY` | TI, TI SDK, Wilson | Return | Store the value in Y. |
| [$4ACB](calls/4A.md#s4ACB) | [18:6127](rom.md#p186127) | `StoN` | TI, TI SDK, Wilson | Return | Store the value in n. |
| [$4ACE](calls/4A.md#s4ACE) | [18:614F](rom.md#p18614F) | `StoT` | TI, TI SDK, Wilson | Return | Store the value in T. |
| [$4AD1](calls/4A.md#s4AD1) | [18:6157](rom.md#p186157) | `StoX` | TI, TI SDK, Wilson | Return | Store the value in X. |
| [$4AD4](calls/4A.md#s4AD4) | [18:615D](rom.md#p18615D) | `StoOther` | TI, TI SDK, Wilson | Return | Store the value in the selected variable. |
| [$4AD7](calls/4A.md#s4AD7) | [18:6635](rom.md#p186635) | `RclAns` | TI, TI SDK, WikiTI, Wilson | Return | Recall the last result Ans. |
| [$4ADA](calls/4A.md#s4ADA) | [18:663A](rom.md#p18663A) | `RclY` | TI, TI SDK, Wilson | Return | Recall Y. |
| [$4ADD](calls/4A.md#s4ADD) | [18:663F](rom.md#p18663F) | `RclN` | TI, TI SDK, Wilson | Return | Recall n. |
| [$4AE0](calls/4A.md#s4AE0) | [18:6644](rom.md#p186644) | `RclX` | TI, TI SDK, Wilson | Return | Recall X. |
| [$4AE3](calls/4A.md#s4AE3) | [18:6647](rom.md#p186647) | `RclVarSym` | TI, TI SDK, WikiTI, Wilson | Return | Recall the value of the named symbol. |
| [$4AE6](calls/4A.md#s4AE6) | [18:66BF](rom.md#p1866BF) | `RclSysTok` | TI, TI SDK, Wilson | Return | Read a system variable selected by its token. |
| [$4AE9](calls/4A.md#s4AE9) | [18:6B15](rom.md#p186B15) | `StMatEl` | TI, TI SDK, Wilson | Return | Store the value in a matrix element. |
| [$4AEC](calls/4A.md#s4AEC) | [18:6B1E](rom.md#p186B1E) | `STLSTVECEL` | Wilson | Return | Store the value in a list or vector element. |
| [$4AEF](calls/4A.md#s4AEF) | [18:71F3](rom.md#p1871F3) | `ConvOP1` | TI, TI SDK, WikiTI, Wilson | Return | Convert the operand in OP1 for storage. |
| [$4AF2](calls/4A.md#s4AF2) | [18:7522](rom.md#p187522) | `Find_Parse_Formula` | TI, TI SDK, Wilson | Return | Find a formula attached to a list before evaluation. |
| [$4AF5](calls/4A.md#s4AF5) | [18:7525](rom.md#p187525) | `PARSE_FORMULA` | Wilson | Return | Evaluate a list’s attached formula if one exists. |
| [$4AF8](calls/4A.md#s4AF8) | [18:5CE7](rom.md#p185CE7) | `ScanExpressionSpan` | Research | Return | Find the extent of an expression in the token stream. One mode also copies the expression into a temporary string. |
| [$4AFB](calls/4A.md#s4AFB) | [18:5DFC](rom.md#p185DFC) | `CheckParserLineEnd` | Research | Return | Check that a parsed program name ends where TI-BASIC allows the statement to end. Invalid trailing tokens can cause a syntax error. |
| [$4AFE](calls/4A.md#s4AFE) | [18:5E22](rom.md#p185E22) | `DispatchParserToken` | Research | [Replay return](live.md#parser) | Resolve a name or Ans in a TI-BASIC expression and continue evaluation. A program name can transfer control to the named program. |

<a id="q4B"></a>
## $4Bxx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4B01](calls/4B.md#s4B01) | [18:5920](rom.md#p185920) | `InitializeThenParse` | Research | Return | Start evaluating a formula with fresh parser flags. Use this entry when the previous expression’s state should be discarded. |
| [$4B04](calls/4B.md#s4B04) | [18:5923](rom.md#p185923) | `ResumeFormulaParser` | Research | Return | Continue evaluating the named equation using the current parser state. The tested Y₁ expression returned its value in OP1. |
| [$4B07](calls/4B.md#s4B07) | [18:592F](rom.md#p18592F) | `EvaluateScratchProgram` | Research | Return | Evaluate the calculator’s scratch program named #. The name in OP1 does not select the program on this path. |
| [$4B0A](calls/4B.md#s4B0A) | [18:6606](rom.md#p186606) | `ErrOnCertainDataTypes` | WikiTI | Return | Reject object types that cannot be used in the current expression. |
| [$4B0D](calls/4B.md#s4B0D) | [18:6618](rom.md#p186618) | `CreatePair` | TI, TI SDK, WikiTI, Wilson | Return | Create the pair of values used by the parser. |
| [$4B10](calls/4B.md#s4B10) | [18:68C2](rom.md#p1868C2) | `PUSHNUM` | Wilson | Return | Push a numeric operand onto the Floating Point Stack and its operation code onto the Operator Stack. |
| [$4B13](calls/4B.md#s4B13) | [18:6F39](rom.md#p186F39) | `INCCURPCERREND` | Wilson | Return | Advance the parser cursor and check for premature end of input. |
| [$4B16](calls/4B.md#s4B16) | [18:6F3C](rom.md#p186F3C) | `ERREND` | Wilson | Return | Report an unexpected end of the expression. |
| [$4B19](calls/4B.md#s4B19) | [18:6F43](rom.md#p186F43) | `COMMAERRF` | Wilson | Return | Check for a comma between function arguments. |
| [$4B1C](calls/4B.md#s4B1C) | [18:6F46](rom.md#p186F46) | `COMMAERR` | Wilson | Return | Reject a missing argument separator. |
| [$4B1F](calls/4B.md#s4B1F) | [18:6F51](rom.md#p186F51) | `STEQARG2` | Wilson | Return | Store an equation argument as a temporary equation with its source location. |
| [$4B22](calls/4B.md#s4B22) | [18:6F57](rom.md#p186F57) | `STEQARG` | Wilson | Return | Save the current argument’s tokens for later evaluation. |
| [$4B25](calls/4B.md#s4B25) | [18:6F5A](rom.md#p186F5A) | `INPARG` | Wilson | Return | Collect the input argument as a temporary equation. |
| [$4B28](calls/4B.md#s4B28) | [18:6F5F](rom.md#p186F5F) | `STEQARG3` | Wilson | Return | Store the argument using the saved parser position. |
| [$4B2B](calls/4B.md#s4B2B) | [18:7014](rom.md#p187014) | `NXTFETCH` | Wilson | Return | Look ahead at the next byte without advancing the parser. |
| [$4B2E](calls/4B.md#s4B2E) | [18:7041](rom.md#p187041) | `CKFETCHVAR` | Wilson | Return | Read a variable name from the token stream. |
| [$4B31](calls/4B.md#s4B31) | [18:7044](rom.md#p187044) | `FETCHVARA` | Wilson | Return | Build a variable descriptor from the token in A. |
| [$4B34](calls/4B.md#s4B34) | [18:706C](rom.md#p18706C) | `FETCHVAR` | Wilson | Return | Decode the variable token in A into an operand name. |
| [$4B37](calls/4B.md#s4B37) | [18:708E](rom.md#p18708E) | `CKENDLIN` | Wilson | Return | Test for a line terminator. |
| [$4B3A](calls/4B.md#s4B3A) | [18:7091](rom.md#p187091) | `CKENDEXP` | Wilson | Return | Test for an expression terminator. |
| [$4B3D](calls/4B.md#s4B3D) | [18:7099](rom.md#p187099) | `CKPARSEND` | Wilson | Return | Check whether parsing has reached the end of the source. |
| [$4B40](calls/4B.md#s4B40) | [18:70A7](rom.md#p1870A7) | `STOTYPEARG` | Wilson | Return | Record the type of the current argument. |
| [$4B43](calls/4B.md#s4B43) | [18:71DF](rom.md#p1871DF) | `ConvDim` | TI, TI SDK, Wilson | Return | Convert a dimension argument to an integer. |
| [$4B46](calls/4B.md#s4B46) | [18:71E2](rom.md#p1871E2) | `ConvDim00` | TI, TI SDK, Wilson | Return | Convert a dimension to an integer using the entry paired with ConvDim at $4B43. |
| [$4B49](calls/4B.md#s4B49) | [18:7258](rom.md#p187258) | `AHEADEQUAL` | Wilson | Return | Look ahead for an equals sign. |
| [$4B4C](calls/4B.md#s4B4C) | [18:725C](rom.md#p18725C) | `PARSAHEADS` | Wilson | Return | Scan ahead in the expression using the saved cursor. |
| [$4B4F](calls/4B.md#s4B4F) | [18:7260](rom.md#p187260) | `PARSAHEAD` | Wilson | Return | Look ahead in the expression. |
| [$4B52](calls/4B.md#s4B52) | [18:7395](rom.md#p187395) | `AnsName` | TI, TI SDK, WikiTI, Wilson | Return | Build the name of the Ans variable. |
| [$4B55](calls/4B.md#s4B55) | [18:739E](rom.md#p18739E) | `STOCMPREALS` | Wilson | Return | Store the real components of the current numeric result. |
| [$4B58](calls/4B.md#s4B58) | [18:7486](rom.md#p187486) | `GETDEPTR` | Wilson | Return | Read the byte addressed by DE into A. |
| [$4B5B](calls/4B.md#s4B5B) | [18:7493](rom.md#p187493) | `PUSH2BOPER` | Wilson | Return | Push a two-byte operator on the Operator Stack. |
| [$4B5E](calls/4B.md#s4B5E) | [18:74A3](rom.md#p1874A3) | `POP2BOPER` | Wilson | Return | Pop a two-byte operator from the Operator Stack. |
| [$4B61](calls/4B.md#s4B61) | [18:74AC](rom.md#p1874AC) | `PUSHOPER` | Wilson | Return | Push an operator onto the Operator Stack. |
| [$4B64](calls/4B.md#s4B64) | [18:74BD](rom.md#p1874BD) | `POPOPER` | Wilson | Return | Pop an operator from the Operator Stack. |
| [$4B67](calls/4B.md#s4B67) | [00:2493](rom.md#p002493) | `FIND_E_UNDEF` | Wilson | Return | Look up the variable and raise an error if it is undefined. |
| [$4B6A](calls/4B.md#s4B6A) | [18:6F6C](rom.md#p186F6C) | `STTMPEQ` | Wilson | Return | Create a temporary equation containing the argument’s tokens and source offset. |
| [$4B6D](calls/4B.md#s4B6D) | [18:6FBB](rom.md#p186FBB) | `FINDEOL` | Wilson | Return | Find the end of the current line. |
| [$4B70](calls/4B.md#s4B70) | [18:6FFD](rom.md#p186FFD) | `BRKINC` | Wilson | Return | Check for a break while advancing the parser. |
| [$4B73](calls/4B.md#s4B73) | [18:7000](rom.md#p187000) | `IncFetch` | WikiTI | Return | Advance the parser pointer at $965D by one. Return the new pointer in BC and the byte it addresses in A. |
| [$4B76](calls/4B.md#s4B76) | [18:7007](rom.md#p187007) | `CURFETCH` | Wilson | Return | Read the current byte within the source bounds. |
| [$4B79](calls/4B.md#s4B79) | [19:4000](rom.md#p194000) | `Random` | TI, TI SDK, Wilson | Return | Generate the next calculator pseudorandom value. |
| [$4B7C](calls/4B.md#s4B7C) | [19:403D](rom.md#p19403D) | `StoRand` | TI, TI SDK, Wilson | Return | Store the random number generator state. |
| [$4B7F](calls/4B.md#s4B7F) | [19:40C1](rom.md#p1940C1) | `RandInit` | TI, TI SDK, WikiTI, Wilson | Return | Initialize the random number generator. |
| [$4B82](calls/4B.md#s4B82) | [19:4126](rom.md#p194126) | `ResetStacks` | WikiTI | Return | Reset the Floating Point Stack, Operator Stack and error stack to their starting positions. |
| [$4B85](calls/4B.md#s4B85) | [19:4139](rom.md#p194139) | `Factorial` | TI, TI SDK, Wilson | Return | Calculate the factorial of the supplied number. |
| [$4B88](calls/4B.md#s4B88) | [02:7A58](rom.md#p027A58) | `YONOFF` | Wilson | Return | Change whether an equation is enabled for graphing. |
| [$4B8B](calls/4B.md#s4B8B) | [02:7B1C](rom.md#p027B1C) | `EQSELUNSEL` | Wilson | Return | Set or clear the graph-selection bit of the equation addressed by HL. |
| [$4B8E](calls/4B.md#s4B8E) | [19:466C](rom.md#p19466C) | `ITSOLVER` | Wilson | Return | Start a graph solver search with the current X as the guess and the graph window as the search interval. |
| [$4B91](calls/4B.md#s4B91) | [19:467E](rom.md#p19467E) | `GRITSOLVER` | Wilson | Return | Search for a root of the equation named in OP1 using two bounds supplied on the Floating Point Stack. |
| [$4B94](calls/4B.md#s4B94) | [19:46A5](rom.md#p1946A5) | `ITSOLVERB` | Wilson | Return | Solve an equation using explicit lower and upper bounds. |
| [$4B97](calls/4B.md#s4B97) | [19:46BC](rom.md#p1946BC) | `ITSOLVERNB` | Wilson | Return | Solve an equation using an initial guess without explicit bounds. |
| [$4B9A](calls/4B.md#s4B9A) | [1A:5D01](rom.md#p1A5D01) | `ExTest_INT` | Wilson | [Program result](live.md#programs) | Dispatch a statistical test by indexing a table of handler addresses with E. |
| [$4B9D](calls/4B.md#s4B9D) | [1A:5EE2](rom.md#p1A5EE2) | `DispatchByByteOffset` | Research | [Program result](live.md#programs) | Select a statistics calculation from a table using a byte offset. TI-BASIC uses this entry for normalpdf( and tpdf(. |
| [$4BA0](calls/4B.md#s4BA0) | [1A:42DB](rom.md#p1A42DB) | `LogGamma` | Wilson | Return | Calculate the base-ten logarithm of the gamma function. |
| [$4BA3](calls/4B.md#s4BA3) | [1A:6378](rom.md#p1A6378) | `OneVar` | TI, TI SDK, Wilson | Return | Compute one-variable statistics for the supplied list. |
| [$4BA6](calls/4B.md#s4BA6) | [1A:7440](rom.md#p1A7440) | `ONEVARS_0` | Wilson | Return | Calculate the unweighted one-variable statistics result. |
| [$4BA9](calls/4B.md#s4BA9) | [1A:7542](rom.md#p1A7542) | `ORDSTAT` | Wilson | Return | Calculate order statistics from the list of observations. |
| [$4BAC](calls/4B.md#s4BAC) | [1A:7AD4](rom.md#p1A7AD4) | `INITSTATANS2` | Wilson | Return | Initialize the statistics result display and regression labels. |
| [$4BAF](calls/4B.md#s4BAF) | [1A:7E10](rom.md#p1A7E10) | `ANOVA_SPEC` | Wilson | Return | Display the Factor or Error row label in an analysis-of-variance table. |
| [$4BB2](calls/4B.md#s4BB2) | [03:4DCE](rom.md#p034DCE) | `OutputExpr` | TI, TI SDK, Wilson | Return | Output the evaluated expression. |
| [$4BB5](calls/4B.md#s4BB5) | [04:44EB](rom.md#p0444EB) | `CentCursor` | WikiTI, Wilson | Return | Center the graph cursor. |
| [$4BB8](calls/4B.md#s4BB8) | [04:475B](rom.md#p04475B) | `TEXT` | Wilson | Return | Draw text at the specified graph position and advance the pen. |
| [$4BBB](calls/4B.md#s4BBB) | [04:4A40](rom.md#p044A40) | `FINISHSPEC` | Wilson | Return | Finish a statistics display and clear its text shadow. |
| [$4BBE](calls/4B.md#s4BBE) | [04:5332](rom.md#p045332) | `TRCYFUNC` | Wilson | Return | Resume tracing a function with the saved graph position. |
| [$4BC1](calls/4B.md#s4BC1) | [04:569C](rom.md#p04569C) | `RCL_SEQ_X` | Wilson | Return | Recall the sequence X value selected by the sequence flags. |
| [$4BC4](calls/4B.md#s4BC4) | [04:5729](rom.md#p045729) | `RCLSEQ2` | Wilson | Return | Recall the sequence value selected by C. |
| [$4BC7](calls/4B.md#s4BC7) | [04:5CC8](rom.md#p045CC8) | `GRPPutAway` | Wilson | Return | Put away the graph context and clear the text shadow. |
| [$4BCA](calls/4B.md#s4BCA) | [04:5E2E](rom.md#p045E2E) | `CKVALDELX` | Wilson | Return | Check horizontal bounds before calculating the graph increment. |
| [$4BCD](calls/4B.md#s4BCD) | [04:5E34](rom.md#p045E34) | `CKVALDELTA` | Wilson | Return | Check the bounds used in a graph increment calculation. |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | `GrBufClr` | TI, TI SDK, WikiTI, Wilson | Return | Erase the 768-byte graph image in RAM. |
| [$4BD3](calls/4B.md#s4BD3) | [04:6181](rom.md#p046181) | `GRBUFCPY_V` | Wilson | Return | Copy the graph image in RAM to the LCD. |
| [$4BD6](calls/4B.md#s4BD6) | [04:6267](rom.md#p046267) | `FNDSELEQ` | Wilson | Return | Locate an equation selected for graphing. |
| [$4BD9](calls/4B.md#s4BD9) | [04:66A1](rom.md#p0466A1) | `CLRGRAPHXY` | Wilson | Return | Clear the graph’s coordinate readout. |
| [$4BDC](calls/4B.md#s4BDC) | [04:6F87](rom.md#p046F87) | `NEDXT_Y_STYLE` | Wilson | Return | Advance to the next equation and load its drawing style. |
| [$4BDF](calls/4B.md#s4BDF) | [04:71BA](rom.md#p0471BA) | `PLOTPT` | Wilson | Return | Plot the point specified by OP1 and OP2. |
| [$4BE2](calls/4B.md#s4BE2) | [04:725F](rom.md#p04725F) | `NEWINDEP` | Wilson | Return | Replace the value at the current independent-variable pointer. |
| [$4BE5](calls/4B.md#s4BE5) | [04:7332](rom.md#p047332) | `DispAxes` | WikiTI | Return | Draw the graph axes. |
| [$4BE8](calls/4B.md#s4BE8) | [04:75E8](rom.md#p0475E8) | `setPenX` | Wilson | Return | Position the pen for the X readout. |
| [$4BEB](calls/4B.md#s4BEB) | [04:7604](rom.md#p047604) | `setPenY` | Wilson | Return | Position the pen for the Y readout. |
| [$4BEE](calls/4B.md#s4BEE) | [04:761B](rom.md#p04761B) | `setPenT` | Wilson | Return | Position the pen for the T readout. |
| [$4BF1](calls/4B.md#s4BF1) | [04:77FC](rom.md#p0477FC) | `TAN_EQU_DISP` | Wilson | Return | Display the equation of the tangent line. |
| [$4BF4](calls/4B.md#s4BF4) | [04:78A0](rom.md#p0478A0) | `PutAns` | Wilson | Return | Display the last answer. |
| [$4BF7](calls/4B.md#s4BF7) | [04:79A0](rom.md#p0479A0) | `DispOP1A` | TI, TI SDK, Wilson | Return | Display the number in OP1 using the requested format. |
| [$4BFA](calls/4B.md#s4BFA) | [04:7C07](rom.md#p047C07) | `MATHTANLN` | Wilson | Return | Prepare a tangent line for the current graph point. In Function mode TI-OS recalls Y and uses the selected equation to obtain the slope. |
| [$4BFD](calls/4B.md#s4BFD) | [04:7D94](rom.md#p047D94) | `ENDDRAW` | Wilson | Return | Finish the drawing operation and update display state. |

<a id="q4C"></a>
## $4Cxx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | `SetTblGraphDraw` | TI, TI SDK, Wilson | Return | Request a graph redraw for the table display. |
| [$4C03](calls/4C.md#s4C03) | [1B:5396](rom.md#p1B5396) | `StartDialog` | WikiTI | [UI return](live.md#monitor) | Start a dialog with the default key handling and reset the selection. |
| [$4C06](calls/4C.md#s4C06) | [1B:5657](rom.md#p1B5657) | `DialogInit` | WikiTI | Return | Save the dialog callback address HL and page A at $8003–$8005, save the context and disable the previous key override. |
| [$4C09](calls/4C.md#s4C09) | [1B:56BC](rom.md#p1B56BC) | `GetDialogNumOP1` | WikiTI | Return | Load dialog number A into OP1 and clear its guard bytes. |
| [$4C0C](calls/4C.md#s4C0C) | [1B:56CA](rom.md#p1B56CA) | `SetDialogNumOP1` | WikiTI | Return | Store the real in OP1 in dialog slot A. |
| [$4C0F](calls/4C.md#s4C0F) | [1B:56DF](rom.md#p1B56DF) | `GetDialogNumHL` | WikiTI | Return | Return the address of dialog number A in HL. |
| [$4C12](calls/4C.md#s4C12) | [1B:56F3](rom.md#p1B56F3) | `CheckInclusiveBounds` | Research | Return | Require OP1 to lie between OP2 and OP3, including the endpoints. An out-of-range argument raises ErrArgument. The check overwrites OP2. |
| [$4C15](calls/4C.md#s4C15) | [1B:5690](rom.md#p1B5690) | `SetDialogKeyOverride` | WikiTI | Return | Install a routine to handle dialog keys. |
| [$4C18](calls/4C.md#s4C18) | [1B:569B](rom.md#p1B569B) | `ResDialogKeyOverride` | WikiTI | Return | Disable the dialog key override. |
| [$4C1B](calls/4C.md#s4C1B) | [1B:5444](rom.md#p1B5444) | `ForceDialogKeypress` | WikiTI | Return | Handle a supplied key as a dialog keypress. |
| [$4C1E](calls/4C.md#s4C1E) | [1B:538B](rom.md#p1B538B) | `DialogStartGetKey` | WikiTI | Return | Begin reading keys for the specified dialog item. |
| [$4C21](calls/4C.md#s4C21) | [1B:5391](rom.md#p1B5391) | `StartDialog_Override` | WikiTI | [UI return](live.md#monitor) | Start a dialog with a caller-supplied key handler. |
| [$4C24](calls/4C.md#s4C24) | [1B:56A0](rom.md#p1B56A0) | `CallDialogCallback` | WikiTI | Return | Invoke the dialog callback if enabled. |
| [$4C27](calls/4C.md#s4C27) | [1B:56AC](rom.md#p1B56AC) | `SetDialogCallback` | WikiTI | Return | Save the page and address of the dialog callback and enable it. |
| [$4C2A](calls/4C.md#s4C2A) | [1B:5674](rom.md#p1B5674) | `ResDialogCallback` | WikiTI | Return | Disable the dialog callback. |
| [$4C2D](calls/4C.md#s4C2D) | [1B:56EA](rom.md#p1B56EA) | `CopyDialogNum` | WikiTI | Return | Copy dialog number B into slot C through OP1. |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | `MemClear` | TI, TI SDK, WikiTI, Wilson | Return | Fill a block starting at HL with zeros. |
| [$4C33](calls/4C.md#s4C33) | [1B:6D50](rom.md#p1B6D50) | `MemSet` | TI, TI SDK, Wilson | Return | Fill a block starting at HL with a repeated byte. |
| [$4C36](calls/4C.md#s4C36) | [1B:7035](rom.md#p1B7035) | `ReloadAppEntryVecs` | TI, TI SDK, Wilson | Return | Restore application entry points used by the OS monitor. |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | `PointOn` | TI, TI SDK, Wilson | Return | Set a pixel at integer graph coordinates in the graph buffer and on the display. |
| [$4C3C](calls/4C.md#s4C3C) | [00:199C](rom.md#p00199C) | `ExecuteNewPrgm` | WikiTI | [Monitor](live.md#monitor) | Create a protected TI-BASIC program from a name and length-prefixed token stream and start it. |
| [$4C3F](calls/4C.md#s4C3F) | [06:5636](rom.md#p065636) | `StrLength` | TI, TI SDK, Wilson | Return | Count bytes up to the zero terminator and return the length in BC. |
| [$4C42](calls/4C.md#s4C42) | [01:5CC0](rom.md#p015CC0) | `VPutMapRec` | WikiTI | Return | Draw the small-font glyph at HL. Its first byte gives the width in pixels to add to penCol. HL and penRow stayed unchanged in the app tests. |
| [$4C45](calls/4C.md#s4C45) | [00:01CD](rom.md#p0001CD) | `GetCurrentPageSub` | WikiTI | Return | Read the currently mapped app page into A. A multipage app can be executing below its header page. |
| [$4C48](calls/4C.md#s4C48) | [1D:610F](rom.md#p1D610F) | `FindAppUp` | TI, TI SDK, Wilson | Return | Search upward through Flash for an application. |
| [$4C4B](calls/4C.md#s4C4B) | [1D:6113](rom.md#p1D6113) | `FindAppDn` | TI, TI SDK, Wilson | Return | Search downward through Flash for an application. |
| [$4C4E](calls/4C.md#s4C4E) | [1D:61C0](rom.md#p1D61C0) | `FindApp` | TI, TI SDK, Wilson | Return | Find the application named in OP1 and return its entry page and address in A and HL. |
| [$4C51](calls/4C.md#s4C51) | [1B:763C](rom.md#p1B763C) | `ExecuteApp` | WikiTI, Wilson | [App entry](applications.md) | Launch an installed Flash application by name. Successful execution continues in the application. |
| [$4C54](calls/4C.md#s4C54) | [1B:70EE](rom.md#p1B70EE) | `MonReset` | WikiTI | Return | Reset monitor state and apply the pending flag masks. |
| [$4C57](calls/4C.md#s4C57) | [1B:7042](rom.md#p1B7042) | `ClearParserSourceType` | Research | Return | Clear the type byte of the parser’s source descriptor while keeping the remaining source information. |
| [$4C5A](calls/4C.md#s4C5A) | [1B:7046](rom.md#p1B7046) | `SetProtectedProgramSourceType` | Research | Return | Mark the parser’s current input as a protected program so TI-OS can distinguish it from an editable program. |
| [$4C5D](calls/4C.md#s4C5D) | [1B:5743](rom.md#p1B5743) | `MatchDialogByte` | Research | Return | Test whether A occurs in a table of 18 dialog codes. Z means the table contains the code. |
| [$4C60](calls/4C.md#s4C60) | [04:42EA](rom.md#p0442EA) | `IBounds` | TI, TI SDK, Wilson | Return | Check integer graph coordinates against the drawing area, excluding the bottom row and right edge. |
| [$4C63](calls/4C.md#s4C63) | [04:42B3](rom.md#p0442B3) | `IOffset` | TI, TI SDK, Wilson | Return | Convert graph coordinates to a byte offset in HL and a pixel mask in A. |
| [$4C66](calls/4C.md#s4C66) | [1B:6D88](rom.md#p1B6D88) | `DrawCirc2` | TI, TI SDK, Wilson | Return | Draw a circle using arguments on the Floating Point Stack. |
| [$4C69](calls/4C.md#s4C69) | [00:03A0](rom.md#p0003A0) | `CanAlphIns` | TI, TI SDK, Wilson | Return | Cancel alphabetic entry and insertion state. |
| [$4C6C](calls/4C.md#s4C6C) | [00:076E](rom.md#p00076E) | `cxRedisp` | Wilson | Return | Call the current context’s redisplay entry point. |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | `GetBaseVer` | TI, TI SDK, WikiTI, Wilson | Return | Read the major and minor OS version numbers in A and B. |
| [$4C72](calls/4C.md#s4C72) | [00:1086](rom.md#p001086) | `OPSet0DE` | Wilson | Return | Write a nine-byte real zero at DE without touching the guard bytes. |
| [$4C75](calls/4C.md#s4C75) | [1B:5100](rom.md#p1B5100) | `AppGetCbl` | TI, TI SDK, Wilson | Return | Request a variable from a Calculator-Based Laboratory device over the link port. |
| [$4C78](calls/4C.md#s4C78) | [1B:5125](rom.md#p1B5125) | `AppGetCalc` | TI, TI SDK, Wilson | Return | Request a variable from another calculator over the link port. |
| [$4C7B](calls/4C.md#s4C7B) | [19:612E](rom.md#p19612E) | `SaveDisp` | TI, TI SDK, Wilson | Return | Copy the LCD image to the buffer at HL. |
| [$4C7E](calls/4C.md#s4C7E) | [1B:767F](rom.md#p1B767F) | `SetIgnoreKey` | Wilson | Return | Set the flag to ignore a key. |
| [$4C81](calls/4C.md#s4C81) | [1B:7684](rom.md#p1B7684) | `SetSendThisKeyBack` | Wilson | Return | Queue the key in A for the keyboard handler. |
| [$4C84](calls/4C.md#s4C84) | [1B:7675](rom.md#p1B7675) | `DisableApd` | TI, TI SDK, Wilson | Return | Disable Automatic Power Down (APD). |
| [$4C87](calls/4C.md#s4C87) | [1B:767A](rom.md#p1B767A) | `EnableApd` | TI, TI SDK, Wilson | Return | Enable Automatic Power Down (APD). |
| [$4C8A](calls/4C.md#s4C8A) | [1B:709B](rom.md#p1B709B) | `EnterKeyLoop` | Research | [Monitor](live.md#monitor) | Return control to the OS key loop using the monitor’s saved stack. Execution will not resume after this BCALL. |
| [$4C8D](calls/4C.md#s4C8D) | [1B:7670](rom.md#p1B7670) | `set2IY34` | Wilson | Return | Set bit 2 of the monitor flag byte at $8A24. |
| [$4C90](calls/4C.md#s4C90) | [00:0A54](rom.md#p000A54) | `forcecmd` | Wilson | [UI return](live.md#monitor) | Switch to the home screen command context. |
| [$4C93](calls/4C.md#s4C93) | [00:02AD](rom.md#p0002AD) | `ApdSetup` | TI, TI SDK, WikiTI, Wilson | Return | Initialize the Automatic Power Down timer. |
| [$4C96](calls/4C.md#s4C96) | [1B:5762](rom.md#p1B5762) | `Get_NumKey` | WikiTI, Wilson | Return | Wait for a numeric key and return its scan code. |
| [$4C99](calls/4C.md#s4C99) | [1B:70FC](rom.md#p1B70FC) | `AppSetup` | WikiTI | Return | Prepare the OS monitor for an application and apply pending flag masks. |
| [$4C9C](calls/4C.md#s4C9C) | [00:0284](rom.md#p000284) | `HandleLinkActivity` | WikiTI | Return | Wait for an interrupt while handling link activity. |
| [$4C9F](calls/4C.md#s4C9F) | [1B:709E](rom.md#p1B709E) | `EnterKeyLoop` | Research | [Monitor](live.md#monitor) | Return control to the OS key loop using the monitor’s saved stack. This entry reaches the same code as $4C8A. |
| [$4CA2](calls/4C.md#s4CA2) | [1B:5A56](rom.md#p1B5A56) | `ReleaseSedit` | Wilson | Return | Leave the small-font editor. Restore the callback address and page from $8195–$8197 to $9870 and $843E and clear bit 1 of $8A1A. |
| [$4CA5](calls/4C.md#s4CA5) | [1B:57CE](rom.md#p1B57CE) | `initsmalleditline` | Wilson | Return | Prepare a line for editing in the small font. |
| [$4CA8](calls/4C.md#s4CA8) | [1B:57F0](rom.md#p1B57F0) | `startsmalledit` | Wilson | [UI return](live.md#monitor) | Edit a small-font line and return the terminating key in A. Apps received kDown, kEnter or kQuit. In the expression editor, ENTER evaluates the line into OP1. |
| [$4CAB](calls/4C.md#s4CAB) | [1B:58CB](rom.md#p1B58CB) | `RouteEditorKey` | Research | Return | Route a key from the small-font editor to the cell selector when the editor is operating inside a cell box. |
| [$4CAE](calls/4C.md#s4CAE) | [01:61DA](rom.md#p0161DA) | `SGetTokString` | Wilson | Return | Expand a token into a counted string for small-font display. |
| [$4CB1](calls/4C.md#s4CB1) | [01:5CE2](rom.md#p015CE2) | `LoadPattern` | TI, TI SDK, Wilson | Return | Load the width and dot pattern of a small-font character. |
| [$4CB4](calls/4C.md#s4CB4) | [1B:5DCC](rom.md#p1B5DCC) | `SStringLength` | TI, TI SDK, Wilson | Return | Measure the pixel width of a counted string in the small font. |
| [$4CB7](calls/4C.md#s4CB7) | [1B:5C50](rom.md#p1B5C50) | `RestorePenColumn` | Research | Return | Restore the saved horizontal position of the small-font pen so drawing can resume in the original column. |
| [$4CBA](calls/4C.md#s4CBA) | [1B:5A89](rom.md#p1B5A89) | `RestoreEditorDisplay` | Research | Return | Restore the small-font editor’s saved screen from appBackUpScreen while preserving the split-screen setting. |
| [$4CBD](calls/4C.md#s4CBD) | [1B:5A7B](rom.md#p1B5A7B) | `DoNothing` | WikiTI | Return | Return immediately with the caller’s registers intact. |
| [$4CC0](calls/4C.md#s4CC0) | [1B:5A44](rom.md#p1B5A44) | `RestoreEditorFrame` | Research | Return | Resume the editor through a saved stack frame. The caller must already have saved an editor context. |
| [$4CC3](calls/4C.md#s4CC3) | [1B:5A2C](rom.md#p1B5A2C) | `SaveEditorDisplay` | Research | Return | Save the editor’s screen and pen position before another operation takes over the display. |
| [$4CC6](calls/4C.md#s4CC6) | [1B:5A7C](rom.md#p1B5A7C) | `EnterSmallEditor` | Research | Return | Enter the small-font editor and set the flag used by its editing loop. |
| [$4CC9](calls/4C.md#s4CC9) | [1B:5CF4](rom.md#p1B5CF4) | `InitializeEditorZero` | Research | Return | Initialize the editor with mode zero. The related entry at $4CF6 accepts the caller’s mode in A. |
| [$4CCC](calls/4C.md#s4CCC) | [1B:5C59](rom.md#p1B5C59) | `RenderEditorTail` | Research | Return | Draw the tokens to the right of the insertion point using the small font. |
| [$4CCF](calls/4C.md#s4CCF) | [1B:5B53](rom.md#p1B5B53) | `BlankToEditorEdge` | Research | Return | Fill the unused part of the current line with blanks to remove characters left behind by an edit. |
| [$4CD2](calls/4C.md#s4CD2) | [1B:5AE1](rom.md#p1B5AE1) | `RenderBeforeCursor` | Research | Return | Redraw text before the insertion point while keeping the editor’s pen position and scroll setting. |
| [$4CD5](calls/4C.md#s4CD5) | [1B:5DEA](rom.md#p1B5DEA) | `MeasureEditorToken` | Research | Return | Measure a token for the small-font editor so it can decide whether the token fits on the line. |
| [$4CD8](calls/4C.md#s4CD8) | [06:4635](rom.md#p064635) | `SeekErrorOffset` | Research | Return | Move the insertion point to the reported error position by stepping over complete tokens. |
| [$4CDB](calls/4C.md#s4CDB) | [1B:6282](rom.md#p1B6282) | `initsmalleditBox` | Wilson | Return | Prepare a box for editing in the small font. |
| [$4CDE](calls/4C.md#s4CDE) | [1B:5A89](rom.md#p1B5A89) | `RestoreEditorDisplay` | Research | Return | Restore the editor’s saved display from appBackUpScreen. This is the same operation as $4CBA. |
| [$4CE1](calls/4C.md#s4CE1) | [1B:6295](rom.md#p1B6295) | `EmptyHook` | WikiTI | Return | Add E to A and return. Entering the $83 byte as code executes ADD A,E. |
| [$4CE4](calls/4C.md#s4CE4) | [1B:5A44](rom.md#p1B5A44) | `RestoreEditorFrame` | Research | Return | Resume a saved editor context using its original stack frame. This shares the return path at $4CC0. |
| [$4CE7](calls/4C.md#s4CE7) | [1B:5A2C](rom.md#p1B5A2C) | `SaveEditorDisplay` | Research | Return | Save the editor’s screen and pen position. This shares the entry at $4CC3. |
| [$4CEA](calls/4C.md#s4CEA) | [1B:63D3](rom.md#p1B63D3) | `InitializeEquationEditor` | Research | Return | Start editing an equation in the small font, beginning on line zero. |
| [$4CED](calls/4C.md#s4CED) | [01:6354](rom.md#p016354) | `ClearRow` | TI, TI SDK, WikiTI, Wilson | Return | Clear one eight-pixel text row on the LCD. |
| [$4CF0](calls/4C.md#s4CF0) | [1B:5AC3](rom.md#p1B5AC3) | `LocatePreviousEditorToken` | Research | Return | Locate the token immediately before the insertion point, allowing for a two-byte token at the end of the text. |
| [$4CF3](calls/4C.md#s4CF3) | [1B:5BD7](rom.md#p1B5BD7) | `PrepareEditorCursor` | Research | Return | Prepare the editor cursor’s character and width. An empty field uses a one-pixel blank. |
| [$4CF6](calls/4C.md#s4CF6) | [1B:5CF5](rom.md#p1B5CF5) | `InitializeEditorWithMode` | Research | Return | Initialize the small-font editor with the mode supplied in A. Use $4CC9 for the zero-mode entry. |
| [$4CF9](calls/4C.md#s4CF9) | [1B:5DE4](rom.md#p1B5DE4) | `DrawEditorTokenBackward` | Research | Return | Draw a small-font token while working backward from the insertion point. |
| [$4CFC](calls/4C.md#s4CFC) | [1B:5EC9](rom.md#p1B5EC9) | `SeekEditorStart` | Research | Return | Move toward the beginning of the edit buffer while tracking where the text falls on screen. |
| [$4CFF](calls/4C.md#s4CFF) | [1B:5F15](rom.md#p1B5F15) | `SeekEditorEnd` | Research | Return | Move toward the end of the edit buffer while tracking changes in the pen’s row and column. |

<a id="q4D"></a>
## $4Dxx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4D02](calls/4D.md#s4D02) | [1B:5F56](rom.md#p1B5F56) | `CursorLeftRedraw` | Research | Return | Reposition the cursor and redraw text after moving left in the small-font editor. |
| [$4D05](calls/4D.md#s4D05) | [1B:5FC6](rom.md#p1B5FC6) | `RedrawFollowingText` | Research | Return | Redraw the text following the insertion point, then restore the saved line and pen position. |
| [$4D08](calls/4D.md#s4D08) | [1B:6005](rom.md#p1B6005) | `RenderSmallTokenString` | Research | Return | Expand a token to its displayed spelling and draw the resulting characters in the small font. |
| [$4D0B](calls/4D.md#s4D0B) | [1B:600C](rom.md#p1B600C) | `RedrawAfterInsert` | Research | Return | Recalculate the display around an insertion, including the width of the preceding token. |
| [$4D0E](calls/4D.md#s4D0E) | [1B:6048](rom.md#p1B6048) | `WalkCountedField` | Research | Return | Process a length-prefixed run of characters at HL. A zero length means there is nothing to draw. |
| [$4D11](calls/4D.md#s4D11) | [1B:6067](rom.md#p1B6067) | `HandleEditorCharacter` | Research | Return | Handle one display character in the small-font editor. A newline advances the line directly. Other characters need a width check. |
| [$4D14](calls/4D.md#s4D14) | [1B:60A1](rom.md#p1B60A1) | `AdvanceEditorLine` | Research | Return | Move the small-font pen to the start of the next editor line. |
| [$4D17](calls/4D.md#s4D17) | [1B:60E9](rom.md#p1B60E9) | `PrepareEditorScroll` | Research | Return | Prepare the line number and saved positions needed to scroll a small-font editing window. |
| [$4D1A](calls/4D.md#s4D1A) | [1B:610D](rom.md#p1B610D) | `RetreatEditorLine` | Research | Return | Move back one editor line. With automatic scrolling off, moving back from line zero wraps the line index to $FF. |
| [$4D1D](calls/4D.md#s4D1D) | [1B:6144](rom.md#p1B6144) | `ScrollEditorUpOrDown` | Research | Return | Scroll the small-font editing window while keeping the run indicator out of the area being moved. |
| [$4D20](calls/4D.md#s4D20) | [1B:6211](rom.md#p1B6211) | `RenderTailToBottom` | Research | Return | Redraw the remaining text from the insertion point to the bottom of the editing window. |
| [$4D23](calls/4D.md#s4D23) | [1B:6247](rom.md#p1B6247) | `FinishEditorLines` | Research | Return | Finish the unused lines below the edited text, up to the configured line limit. |
| [$4D26](calls/4D.md#s4D26) | [07:54AB](rom.md#p0754AB) | `AppScreenUpDown` | Wilson | Return | Scroll bands of text vertically on the LCD. |
| [$4D29](calls/4D.md#s4D29) | [07:54BA](rom.md#p0754BA) | `AppScreenUpDown1` | Wilson | Return | Copy text bands vertically using the alternate scrolling entry. |
| [$4D2C](calls/4D.md#s4D2C) | [1B:6406](rom.md#p1B6406) | `CheckEditorRestore` | Research | Return | Decide whether the editor needs to restore its saved screen. Carry set on entry selects the restore path. |
| [$4D2F](calls/4D.md#s4D2F) | [1B:57BA](rom.md#p1B57BA) | `initsmalleditlinevar` | Wilson | Return | Prepare a variable for editing on a small-font line. A:HL returned the editor callback at $1B:5A7B on OS 1.16. |
| [$4D32](calls/4D.md#s4D32) | [1B:57C4](rom.md#p1B57C4) | `initsmalleditlineop1` | Wilson | Return | Prepare the OP1 input for editing on a small-font line. |
| [$4D35](calls/4D.md#s4D35) | [1B:626E](rom.md#p1B626E) | `initsmalleditboxvar` | Wilson | Return | Prepare a variable for editing in a small-font box. |
| [$4D38](calls/4D.md#s4D38) | [1B:6278](rom.md#p1B6278) | `initsmalleditboxop1` | Wilson | Return | Prepare the OP1 input for editing in a small-font box. |
| [$4D3B](calls/4D.md#s4D3B) | [06:5DB8](rom.md#p065DB8) | `ResetAndQueueEditorText` | Research | Return | Clear the current edit buffer and queue replacement text for the small-font editor. |
| [$4D3E](calls/4D.md#s4D3E) | [1B:5397](rom.md#p1B5397) | `StartDialogWithIndex` | Research | [UI return](live.md#monitor) | Start a dialog with a caller-selected index in A. StartDialog selects index zero. |
| [$4D41](calls/4D.md#s4D41) | [00:25AF](rom.md#p0025AF) | `ErrCustom1` | WikiTI | Error handler | Raise custom error $AB and resume at the saved error handler. |
| [$4D44](calls/4D.md#s4D44) | [00:25B3](rom.md#p0025B3) | `ErrCustom2` | WikiTI | Error handler | Raise custom error $AC and resume at the saved error handler. |
| [$4D47](calls/4D.md#s4D47) | [1B:74CF](rom.md#p1B74CF) | `AppStartMouse` | WikiTI, Wilson | Return | Start keyboard control of the application’s on-screen pointer. |
| [$4D4A](calls/4D.md#s4D4A) | [1B:74D2](rom.md#p1B74D2) | `PrepareThenWaitForKey` | Research | Return | Prepare the cursor masks before waiting for an editor key. |
| [$4D4D](calls/4D.md#s4D4D) | [1B:74D5](rom.md#p1B74D5) | `WaitForEditorKey` | Research | Return | Wait for a nonzero key code, allowing the CPU to halt between interrupts. |
| [$4D50](calls/4D.md#s4D50) | [1B:73AF](rom.md#p1B73AF) | `PrepareEditorMasks` | Research | Return | Prepare the display masks used while the editor waits for input. |
| [$4D53](calls/4D.md#s4D53) | [1B:73A5](rom.md#p1B73A5) | `AppEraseMouse` | WikiTI, Wilson | Return | Remove the application pointer from the display and update its visibility flags. |
| [$4D56](calls/4D.md#s4D56) | [1B:7186](rom.md#p1B7186) | `InitializeMouseState` | Research | Return | Set up the on-screen pointer near the middle of the LCD and save its initial drawing state. |
| [$4D59](calls/4D.md#s4D59) | [1B:642E](rom.md#p1B642E) | `IndexTimesTwelve` | Research | Return | Multiply the low seven bits of A by 12 and return the byte offset in HL. |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | `ClearRect` | TI, TI SDK, Wilson | Return | Erase the pixels in a rectangle, including its edges. |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | `InvertRect` | TI, TI SDK, Wilson | Return | Reverse the color of every pixel in a rectangle. |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | `FillRect` | TI, TI SDK, Wilson | Return | Turn on all pixels in a rectangle. |
| [$4D65](calls/4D.md#s4D65) | [1B:762C](rom.md#p1B762C) | `AppUpdateMouse` | WikiTI, Wilson | Return | Process pointer input and update the saved position. |
| [$4D68](calls/4D.md#s4D68) | [1B:7293](rom.md#p1B7293) | `ProcessEditorMasks` | Research | Return | Update the on-screen pointer by combining its shape masks with the saved display underneath it. |
| [$4D6B](calls/4D.md#s4D6B) | [01:6031](rom.md#p016031) | `RestoreTextState` | Research | Return | Restore the text cursor and saved display flags so normal text output can resume. |
| [$4D6E](calls/4D.md#s4D6E) | [1B:6BAE](rom.md#p1B6BAE) | `initcellbox` | Wilson | Return | Set the bounds, mode bitmap and cursor options for a box of selectable cells. |
| [$4D71](calls/4D.md#s4D71) | [1B:6C21](rom.md#p1B6C21) | `drawcell` | Wilson | Return | Draw the cell selected by A. |
| [$4D74](calls/4D.md#s4D74) | [1B:6C2B](rom.md#p1B6C2B) | `DrawCellFromB` | Research | Return | Draw the cell whose index is in B. The usual drawing entry takes the index in A. |
| [$4D77](calls/4D.md#s4D77) | [1B:6C13](rom.md#p1B6C13) | `invertcell` | Wilson | Return | Reverse the display colors of cell A. |
| [$4D7A](calls/4D.md#s4D7A) | [1B:6D2C](rom.md#p1B6D2C) | `setcelloverride` | Wilson | Return | Install a page and address for custom cell handling. |
| [$4D7D](calls/4D.md#s4D7D) | [1B:6516](rom.md#p1B6516) | `DrawRectBorder` | TI, TI SDK, WikiTI, Wilson | Return | Draw just the outline of a rectangle. |
| [$4D80](calls/4D.md#s4D80) | [1B:6C05](rom.md#p1B6C05) | `ClearCell` | Wilson | Return | Erase the contents of cell A. |
| [$4D83](calls/4D.md#s4D83) | [1B:6BF9](rom.md#p1B6BF9) | `covercell` | Wilson | Return | Cover the display area of cell A. |
| [$4D86](calls/4D.md#s4D86) | [1B:6512](rom.md#p1B6512) | `EraseRectBorder` | TI, TI SDK, WikiTI, Wilson | Return | Erase the outline of a rectangle. |
| [$4D89](calls/4D.md#s4D89) | [1B:643A](rom.md#p1B643A) | `FillRectPattern` | TI, TI SDK, Wilson | Return | Tile a bitmap pattern across a rectangle. |
| [$4D8C](calls/4D.md#s4D8C) | [1B:654B](rom.md#p1B654B) | `DrawRectBorderClear` | TI, TI SDK, Wilson | Return | Draw a rectangular outline and clear the interior. |
| [$4D8F](calls/4D.md#s4D8F) | [1B:7636](rom.md#p1B7636) | `WaitWithAlternateMask` | Research | Return | Wait for an editor key using the alternate cursor mask. |
| [$4D92](calls/4D.md#s4D92) | [04:40AD](rom.md#p0440AD) | `StyledPointStep` | Research | Return | Advance one step of a styled graph line. The current graph style and step count determine the vertical adjustment. |
| [$4D95](calls/4D.md#s4D95) | [04:401B](rom.md#p04401B) | `VerticalLine` | WikiTI | Return | Draw a vertical line at the selected graph column. |
| [$4D98](calls/4D.md#s4D98) | [04:4304](rom.md#p044304) | `IBoundsFull` | TI, TI SDK, Wilson | Return | Check integer coordinates against the full display, including the outermost pixels. |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | `DisplayImage` | TI, TI SDK, Wilson | Return | Draw a bitmap with its top left corner at row D and column E. |
| [$4D9E](calls/4D.md#s4D9E) | [1B:68A6](rom.md#p1B68A6) | `MergeMaskedPixels` | Research | Return | Replace only the pixels selected by the mask at HL. Keep the other pixels from the original display byte. |
| [$4DA1](calls/4D.md#s4DA1) | [1B:6C2C](rom.md#p1B6C2C) | `PreservePenAroundDraw` | Research | Return | Draw the selected item without moving the caller’s small-font pen. |
| [$4DA4](calls/4D.md#s4DA4) | [1B:72F7](rom.md#p1B72F7) | `AdjustThenRestore` | Research | Return | Adjust the pointer position using the current direction flags before restoring the saved coordinates. |
| [$4DA7](calls/4D.md#s4DA7) | [1B:719E](rom.md#p1B719E) | `ShiftPairedRowsLeft` | Research | Return | Shift each pair of display bytes one pixel to the left, carrying a bit from one byte into the other. |
| [$4DAA](calls/4D.md#s4DAA) | [1B:71AA](rom.md#p1B71AA) | `ShiftSavedMouseBytesUp` | Research | Return | Shift the saved background under the on-screen pointer as it moves vertically. The bottom edge limits the rows written. |
| [$4DAD](calls/4D.md#s4DAD) | [1B:71E7](rom.md#p1B71E7) | `ShiftSavedDisplayBytes` | Research | Return | Move saved background bytes in the opposite direction from $4DAA and refill the exposed part when the mode allows it. |
| [$4DB0](calls/4D.md#s4DB0) | [1B:721B](rom.md#p1B721B) | `AdvanceClippedPointer` | Research | Return | Advance HL by the number of pointer rows that still fit at the bottom of the LCD, up to three bytes. |
| [$4DB3](calls/4D.md#s4DB3) | [1B:7230](rom.md#p1B7230) | `WriteClippedDisplayByte` | Research | Return | Select the visible byte of the pointer image and write it to the LCD. |
| [$4DB6](calls/4D.md#s4DB6) | [1B:7234](rom.md#p1B7234) | `WriteDisplayByte` | Research | Return | Write the byte in A at an LCD position relative to the saved drawing coordinates. |
| [$4DB9](calls/4D.md#s4DB9) | [1B:7256](rom.md#p1B7256) | `ReadDisplayByte` | Research | Return | Read a byte of the LCD at the current drawing offset and save it at HL. |
| [$4DBC](calls/4D.md#s4DBC) | [1B:7253](rom.md#p1B7253) | `ReadClippedDisplayByte` | Research | Return | Adjust the destination for the bottom edge of the LCD before reading the display byte. |
| [$4DBF](calls/4D.md#s4DBF) | [1B:7281](rom.md#p1B7281) | `AdjustCoordinate` | Research | Return | Move the saved coordinate one step according to the direction flags. Opposite requests cancel. |
| [$4DC2](calls/4D.md#s4DC2) | [1B:73B7](rom.md#p1B73B7) | `ProcessMouseColumns` | Research | Return | Select which columns of the on-screen pointer need to be drawn or erased. |
| [$4DC5](calls/4D.md#s4DC5) | [1B:73F2](rom.md#p1B73F2) | `ApplyMouseColumnMask` | Research | Return | Combine one column of the pointer mask with the background saved for that column. |
| [$4DC8](calls/4D.md#s4DC8) | [04:438C](rom.md#p04438C) | `CPoint` | TI, TI SDK, Wilson | Return | Convert the real coordinates in OP1 and OP2 to pixels and plot the point. |
| [$4DCB](calls/4D.md#s4DCB) | [1D:4022](rom.md#p1D4022) | `DeleteApp` | WikiTI, Wilson | Return | Request deletion of a Flash application. The missing-application path sets carry and leaves Flash unchanged. |
| [$4DCE](calls/4D.md#s4DCE) | [1B:72FA](rom.md#p1B72FA) | `RestoreCoordinatePair` | Research | Return | Restore the previous pointer coordinates and clear the movement flags. |
| [$4DD1](calls/4D.md#s4DD1) | [1B:6943](rom.md#p1B6943) | `setmodecellflag` | Wilson | Return | Set the selected cell’s bit in the mode bitmap. |
| [$4DD4](calls/4D.md#s4DD4) | [1B:6949](rom.md#p1B6949) | `resetmodecellflag` | Wilson | Return | Clear the selected cell’s bit in the mode bitmap. |
| [$4DD7](calls/4D.md#s4DD7) | [1B:6952](rom.md#p1B6952) | `ismodecellset` | Wilson | Return | Test the selected cell’s bit in the mode bitmap. |
| [$4DDA](calls/4D.md#s4DDA) | [1B:695A](rom.md#p1B695A) | `getmodecellflag` | Wilson | Return | Read the byte containing the selected cell’s mode bit. |
| [$4DDD](calls/4D.md#s4DDD) | [1B:69AB](rom.md#p1B69AB) | `LoadCurrentCell` | Research | Return | Load the active cell’s record so the editor can use its position, appearance and navigation information. |
| [$4DE0](calls/4D.md#s4DE0) | [1B:69EC](rom.md#p1B69EC) | `CellBoxManager` | Wilson | Return | Manage key input and selection in a box of cells. |
| [$4DE3](calls/4D.md#s4DE3) | [1B:69EF](rom.md#p1B69EF) | `startnewcell` | Wilson | Return | Load the newly selected cell and begin processing input. |
| [$4DE6](calls/4D.md#s4DE6) | [1B:69CE](rom.md#p1B69CE) | `PrepareCellCursor` | Research | Return | Set up the blinking cursor for the current cell if that cell’s flags allow it. |
| [$4DE9](calls/4D.md#s4DE9) | [1B:6AE7](rom.md#p1B6AE7) | `CellCursorHandle` | Wilson | Return | Save the active cell for cursor updates and process its cursor callback. |
| [$4DEC](calls/4D.md#s4DEC) | [1B:6C25](rom.md#p1B6C25) | `DispatchCellDraw` | Research | Return | Give the application a chance to draw a cell. If the override declines, use the standard TI-OS drawing code. |
| [$4DEF](calls/4D.md#s4DEF) | [1B:6D37](rom.md#p1B6D37) | `InvokeCellOverride` | Research | Return | Invoke the registered cell override when enabled. With no override, return Z so the standard action can proceed. |
| [$4DF2](calls/4D.md#s4DF2) | [1B:6C02](rom.md#p1B6C02) | `ClearCurCell` | Wilson | Return | Clear the currently selected cell. |
| [$4DF5](calls/4D.md#s4DF5) | [1B:6C1E](rom.md#p1B6C1E) | `drawcurcell` | Wilson | Return | Redraw the currently selected cell. |
| [$4DF8](calls/4D.md#s4DF8) | [1B:6C10](rom.md#p1B6C10) | `invertcurcell` | Wilson | Return | Invert the currently selected cell. |
| [$4DFB](calls/4D.md#s4DFB) | [1B:6BF6](rom.md#p1B6BF6) | `covercurcell` | Wilson | Return | Cover the currently selected cell. |
| [$4DFE](calls/4D.md#s4DFE) | [1B:6B24](rom.md#p1B6B24) | `BlinkCell` | Wilson | Return | Toggle the blink state of a specified cell. |

<a id="q4E"></a>
## $4Exx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4E01](calls/4E.md#s4E01) | [1B:6B2A](rom.md#p1B6B2A) | `BlinkCellNoLookUp` | Wilson | Return | Toggle blinking using the cell record already loaded. |
| [$4E04](calls/4E.md#s4E04) | [1B:6B21](rom.md#p1B6B21) | `BlinkCurCell` | Wilson | Return | Toggle blinking for the current cell. |
| [$4E07](calls/4E.md#s4E07) | [1B:6B17](rom.md#p1B6B17) | `BlinkCellToOn` | Wilson | Return | Switch a specified cell to the visible blink phase. |
| [$4E0A](calls/4E.md#s4E0A) | [1B:6B1D](rom.md#p1B6B1D) | `BlinkCellToOnNoLookUp` | Wilson | Return | Switch the loaded cell record to the visible blink phase. |
| [$4E0D](calls/4E.md#s4E0D) | [1B:6B14](rom.md#p1B6B14) | `BlinkCurCellToOn` | Wilson | Return | Switch the current cell to the visible blink phase. |
| [$4E10](calls/4E.md#s4E10) | [1B:6ADC](rom.md#p1B6ADC) | `BlinkCellToOff` | Wilson | Return | Switch a specified cell to the hidden blink phase. |
| [$4E13](calls/4E.md#s4E13) | [1B:6AE2](rom.md#p1B6AE2) | `BlinkCellToOffNoLookUp` | Wilson | Return | Switch the loaded cell record to the hidden blink phase. |
| [$4E16](calls/4E.md#s4E16) | [1B:6AD9](rom.md#p1B6AD9) | `BlinkCurCellToOff` | Wilson | Return | Switch the current cell to the hidden blink phase. |
| [$4E19](calls/4E.md#s4E19) | [1B:6957](rom.md#p1B6957) | `CurrentCellBitmapByte` | Research | Return | Locate the bitmap byte and bit for the active cell. A contains the entire byte and C selects this cell’s bit. |
| [$4E1C](calls/4E.md#s4E1C) | [1B:6904](rom.md#p1B6904) | `RunCellSelectionLoop` | Research | Return | Run the cell selection loop until the user chooses an item or leaves the box. |
| [$4E1F](calls/4E.md#s4E1F) | [1B:57E1](rom.md#p1B57E1) | `startsmalleditreturn` | Wilson | Return | Enter the small-font editor after saving the BCALL return frame so editing can resume the caller. |
| [$4E22](calls/4E.md#s4E22) | [1B:6937](rom.md#p1B6937) | `TranslateCellAction` | Research | Return | Translate a cell selection into a normal or extended key code for the editor. |
| [$4E25](calls/4E.md#s4E25) | [1B:69F9](rom.md#p1B69F9) | `ResolveCellNeighbor` | Research | Return | Look up the action for a key in the current cell record. Keys 1 through 4 select individual bytes and key 5 returns a word in DE. |
| [$4E28](calls/4E.md#s4E28) | [1B:6A43](rom.md#p1B6A43) | `CellkHandle` | Wilson | Return | Process the current key in the active cell. In the character picker, copy the pending cell number from $816C to $8162. |
| [$4E2B](calls/4E.md#s4E2B) | [1B:63EE](rom.md#p1B63EE) | `errchkalphabox` | Wilson | Return | Refresh the selected cell and editor state during the alphabetic input check. |
| [$4E2E](calls/4E.md#s4E2E) | [1B:63F3](rom.md#p1B63F3) | `RebuildCellBox` | Research | Return | Redraw a cell box using its saved corner coordinates. |
| [$4E31](calls/4E.md#s4E31) | [1B:6985](rom.md#p1B6985) | `ReadTableHeaderOrRecord` | Research | Return | Read the table header for index one or locate a cell record for another index. |
| [$4E34](calls/4E.md#s4E34) | [1B:6BE6](rom.md#p1B6BE6) | `DrawCellsDescending` | Research | Return | Draw the requested number of cells from the highest index down. |
| [$4E37](calls/4E.md#s4E37) | [1B:6BC5](rom.md#p1B6BC5) | `DrawCellBox` | Research | Return | Save the corners of a cell box, clear its interior and draw its border if requested. |
| [$4E3A](calls/4E.md#s4E3A) | [1B:6A30](rom.md#p1B6A30) | `eraseallcells` | Wilson | Return | Erase the cells in the box and reset the selection. |
| [$4E3D](calls/4E.md#s4E3D) | [1B:694F](rom.md#p1B694F) | `iscurmodecellset` | Wilson | Return | Test the mode bit of the current cell. |
| [$4E40](calls/4E.md#s4E40) | [1B:6FD0](rom.md#p1B6FD0) | `LoadIndexedStringWindow` | Research | Return | Locate a numbered string in a table of zero-terminated strings. The first string is number one. |
| [$4E43](calls/4E.md#s4E43) | [1B:68E5](rom.md#p1B68E5) | `initalphabox` | Wilson | Return | Initialize an alphabetic input box from its bounds and character table. |
| [$4E46](calls/4E.md#s4E46) | [1B:6FE1](rom.md#p1B6FE1) | `LoadRelocatedRecord` | Research | Return | Copy a cell record into the editor’s work area and adjust its relative coordinates for the current box. |
| [$4E49](calls/4E.md#s4E49) | [1B:69AE](rom.md#p1B69AE) | `LoadCellRecord` | Research | Return | Load the cell selected by A into the work area, consulting the application override when enabled. |
| [$4E4C](calls/4E.md#s4E4C) | [1B:6C19](rom.md#p1B6C19) | `drawblnkcell` | Wilson | Return | Draw the cell saved for blinking, even if the selection has moved. |
| [$4E4F](calls/4E.md#s4E4F) | [1B:6BFD](rom.md#p1B6BFD) | `ClearBlnkCell` | Wilson | Return | Clear the cell saved for blinking. |
| [$4E52](calls/4E.md#s4E52) | [1B:6C0B](rom.md#p1B6C0B) | `invertblnkcell` | Wilson | Return | Invert the cell saved for blinking. |
| [$4E55](calls/4E.md#s4E55) | [1B:74E9](rom.md#p1B74E9) | `DispatchMouseKey` | Research | Return | Interpret a key while the on-screen pointer is active and remember the previous pointer position. |
| [$4E58](calls/4E.md#s4E58) | [1B:748D](rom.md#p1B748D) | `PositionMouseFromHL` | Research | Return | Move the on-screen pointer from the center of the display toward the coordinates in H and L. |
| [$4E5B](calls/4E.md#s4E5B) | [1B:74BC](rom.md#p1B74BC) | `StepMouse` | Research | Return | Process one pointer movement and update the affected display columns. |
| [$4E5E](calls/4E.md#s4E5E) | [18:7EF5](rom.md#p187EF5) | `ReadProgramString` | Research | [UI return](live.md#monitor) | Read a TI-BASIC string variable from the keyboard. Input Str1 uses this path for text. |
| [$4E61](calls/4E.md#s4E61) | [18:7EFB](rom.md#p187EFB) | `ReadProgramExpression` | Research | [UI return](live.md#monitor) | Read an expression from the keyboard for a TI-BASIC variable. Input X and Prompt X both use this path. |
| [$4E64](calls/4E.md#s4E64) | [18:7F8F](rom.md#p187F8F) | `WaitAfterResult` | Research | Return | Leave a result on screen and wait for a key before continuing. |
| [$4E67](calls/4E.md#s4E67) | [04:4008](rom.md#p044008) | `HorizontalLine` | WikiTI | Return | Draw a horizontal line at the selected graph row. |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | `CreateAppVar` | TI, TI SDK, WikiTI, Wilson | Return | Create an AppVar with a Symbol Table entry, a two-byte length and space for the application’s data. |
| [$4E6D](calls/4E.md#s4E6D) | [00:1D23](rom.md#p001D23) | `CreateProtProg` | TI, TI SDK, WikiTI, Wilson | Return | Allocate a protected program and its Symbol Table entry. |
| [$4E70](calls/4E.md#s4E70) | [00:1CF9](rom.md#p001CF9) | `CreateVar` | WikiTI | Return | Create the variable named in OP1 with HL bytes of data. In the app tests BC returned the size and DE pointed to the two-byte length preceding the data. |
| [$4E73](calls/4E.md#s4E73) | [07:570C](rom.md#p07570C) | `AsmComp` | WikiTI | Return | Compile hexadecimal assembly program text into a protected program of machine-code bytes. |
| [$4E76](calls/4E.md#s4E76) | [07:5769](rom.md#p075769) | `GetAsmSize` | WikiTI | Return | Count the machine-code bytes represented by pairs of hexadecimal digits. |
| [$4E79](calls/4E.md#s4E79) | [07:5786](rom.md#p075786) | `SquishPrgm` | WikiTI | Return | Pack hexadecimal digit pairs into bytes, skipping line breaks. |
| [$4E7C](calls/4E.md#s4E7C) | [07:57AA](rom.md#p0757AA) | `ExecutePrgm` | WikiTI, Wilson | Return | Run an assembly program and resume the caller when the program returns. |
| [$4E7F](calls/4E.md#s4E7F) | [07:5886](rom.md#p075886) | `ChkFindSymAsm` | WikiTI | Return | Look up an assembly program and position HL past its identifying token. |
| [$4E82](calls/4E.md#s4E82) | [18:40C0](rom.md#p1840C0) | `ParsePrgmName` | WikiTI | Return | Read a program name from the token stream into OP1. |
| [$4E85](calls/4E.md#s4E85) | [02:6A40](rom.md#p026A40) | `CSub` | TI, TI SDK | Return | Subtract OP1 + i·OP2 from the complex number on the Floating Point Stack and pop both stacked components. |
| [$4E88](calls/4E.md#s4E88) | [02:6A43](rom.md#p026A43) | `CAdd` | TI, TI SDK | Return | Add OP1 + i·OP2 to the stacked complex number and pop both stacked components. |
| [$4E8B](calls/4E.md#s4E8B) | [02:6A52](rom.md#p026A52) | `CSquare` | TI, TI SDK | Return | Square the complex number whose real part is in OP1 and imaginary part is in OP2. |
| [$4E8E](calls/4E.md#s4E8E) | [02:6A55](rom.md#p026A55) | `CMult` | TI, TI SDK | Return | Multiply the stacked complex number by OP1 + i·OP2 and pop both stacked components. |
| [$4E91](calls/4E.md#s4E91) | [02:6A8E](rom.md#p026A8E) | `CRecip` | TI, TI SDK | Return | Calculate the reciprocal of OP1 + i·OP2. |
| [$4E94](calls/4E.md#s4E94) | [02:6A9B](rom.md#p026A9B) | `CDiv` | TI, TI SDK | Return | Divide the stacked complex number by OP1 + i·OP2 and pop both stacked components. |
| [$4E97](calls/4E.md#s4E97) | [02:6AEF](rom.md#p026AEF) | `CAbs` | TI, TI SDK | Return | Calculate the magnitude of OP1 + i·OP2 and return it in OP1. |
| [$4E9A](calls/4E.md#s4E9A) | [02:6B19](rom.md#p026B19) | `SquaredMagnitude` | Research | Return | Return x² + y² in OP1 for x in OP1 and y in OP2. This is the squared magnitude of a complex number. |
| [$4E9D](calls/4E.md#s4E9D) | [02:6B2C](rom.md#p026B2C) | `CSqRoot` | TI, TI SDK | Return | Take the complex square root of OP1 + i·OP2. |
| [$4EA0](calls/4E.md#s4EA0) | [02:6B72](rom.md#p026B72) | `CLN` | TI, TI SDK | Return | Calculate the complex natural logarithm of OP1 + i·OP2. |
| [$4EA3](calls/4E.md#s4EA3) | [02:6B8F](rom.md#p026B8F) | `CLog` | TI, TI SDK | Return | Calculate the complex base-ten logarithm of OP1 + i·OP2. |
| [$4EA6](calls/4E.md#s4EA6) | [02:6BB0](rom.md#p026BB0) | `CTenX` | TI, TI SDK | Return | Raise ten to the complex power OP1 + i·OP2. |
| [$4EA9](calls/4E.md#s4EA9) | [02:6BC5](rom.md#p026BC5) | `CEtoX` | TI, TI SDK | Return | Raise e to the complex power OP1 + i·OP2. |
| [$4EAC](calls/4E.md#s4EAC) | [02:6BE3](rom.md#p026BE3) | `CXrootY` | TI, TI SDK | Return | Calculate the complex xth root of y using the stacked and register operands. |
| [$4EAF](calls/4E.md#s4EAF) | [02:6BF0](rom.md#p026BF0) | `ComplexPowerContinuation` | Research | Return | Continue a complex power calculation using an existing stack frame. An ordinary call would supply the wrong stack contents. |
| [$4EB2](calls/4E.md#s4EB2) | [02:6C04](rom.md#p026C04) | `CYtoX` | TI, TI SDK | Return | Calculate y raised to the power x using the stacked and register complex operands. |
| [$4EB5](calls/4E.md#s4EB5) | [02:6C37](rom.md#p026C37) | `Conj` | TI, TI SDK | Return | Take the complex conjugate by reversing the sign of the imaginary part. |
| [$4EB8](calls/4E.md#s4EB8) | [02:6C3C](rom.md#p026C3C) | `CMltByReal` | TI, TI SDK | Return | Multiply both components of OP1 + i·OP2 by the real in OP3. |
| [$4EBB](calls/4E.md#s4EBB) | [02:6C54](rom.md#p026C54) | `CDivByReal` | TI, TI SDK | Return | Divide both components of OP1 + i·OP2 by the real in OP3. |
| [$4EBE](calls/4E.md#s4EBE) | [02:6C65](rom.md#p026C65) | `CTrunc` | TI, TI SDK | Return | Truncate the real and imaginary components separately. |
| [$4EC1](calls/4E.md#s4EC1) | [02:6C77](rom.md#p026C77) | `CFrac` | TI, TI SDK | Return | Extract the fractional part of each component of a complex number. |
| [$4EC4](calls/4E.md#s4EC4) | [02:6C85](rom.md#p026C85) | `CIntgr` | TI, TI SDK | Return | Apply the calculator’s integer function to each component of a complex number. |
| [$4EC7](calls/4E.md#s4EC7) | [1C:4008](rom.md#p1C4008) | `SendHeaderPacket` | WikiTI | Return | Send a variable header describing the type, size and name of the object to transfer. |
| [$4ECA](calls/4E.md#s4ECA) | [1C:406B](rom.md#p1C406B) | `CancelTransmission` | WikiTI | Return | Send a cancellation packet with the reason supplied in A. |
| [$4ECD](calls/4E.md#s4ECD) | [1C:4073](rom.md#p1C4073) | `SendScreenContents` | WikiTI | Return | Acknowledge a screen request and send the 768 LCD bytes with their checksum. |
| [$4ED0](calls/4E.md#s4ED0) | [1C:40C5](rom.md#p1C40C5) | `SendRAMVarData` | WikiTI | Return | Send a variable’s data from RAM as a DATA packet with a checksum. |
| [$4ED3](calls/4E.md#s4ED3) | [1C:40D1](rom.md#p1C40D1) | `SendRAMCmd` | WikiTI | Return | Send a link command with its payload in RAM. |
| [$4ED6](calls/4E.md#s4ED6) | [1C:4131](rom.md#p1C4131) | `SendPacket` | WikiTI | Return | Send a packet with a header, payload and checksum. |
| [$4ED9](calls/4E.md#s4ED9) | [1C:4170](rom.md#p1C4170) | `ReceiveAck` | WikiTI | Return | Read the peer’s acknowledgment packet. |
| [$4EDC](calls/4E.md#s4EDC) | [1C:4193](rom.md#p1C4193) | `Send4BytePacket` | WikiTI | Return | Send a four-byte command header and wait for the peer’s response. |
| [$4EDF](calls/4E.md#s4EDF) | [1C:41A4](rom.md#p1C41A4) | `SendDataByte` | WikiTI | Return | Send the byte in C and add it to the running 16-bit checksum. |
| [$4EE2](calls/4E.md#s4EE2) | [1C:41BC](rom.md#p1C41BC) | `Send4Bytes` | WikiTI | Return | Send the four bytes of the current packet header and reset the checksum. |
| [$4EE5](calls/4E.md#s4EE5) | [1C:4206](rom.md#p1C4206) | `SendAByte` | TI, TI SDK, WikiTI | Return | Transmit the byte in A over the two-wire link. |
| [$4EE8](calls/4E.md#s4EE8) | [1C:4207](rom.md#p1C4207) | `SendCByte` | WikiTI | Return | Transmit the byte in C over the two-wire link. |
| [$4EEB](calls/4E.md#s4EEB) | [1C:424E](rom.md#p1C424E) | `GetSmallPacket` | WikiTI | Return | Read a short payload and its checksum after the header has been received. |
| [$4EEE](calls/4E.md#s4EEE) | [1C:425A](rom.md#p1C425A) | `GetDataPacket` | WikiTI | Return | Receive a DATA packet into the buffer at DE and check its checksum. |
| [$4EF1](calls/4E.md#s4EF1) | [1C:42F4](rom.md#p1C42F4) | `SendAck` | WikiTI | Return | Send an acknowledgment and restore the previous header. |
| [$4EF4](calls/4E.md#s4EF4) | [1C:4331](rom.md#p1C4331) | `Get4Bytes` | WikiTI | Return | Receive a full four-byte link header into $8674. |
| [$4EF7](calls/4E.md#s4EF7) | [1C:4334](rom.md#p1C4334) | `Get3Bytes` | WikiTI | Return | Complete a link header using the device ID in A followed by three bytes from the wire. |
| [$4EFA](calls/4E.md#s4EFA) | [1C:4395](rom.md#p1C4395) | `Rec1stByte` | TI, TI SDK | Return | Read the first byte of a link transmission into A and C. |
| [$4EFD](calls/4E.md#s4EFD) | [1C:439C](rom.md#p1C439C) | `Rec1stByteNC` | TI, TI SDK | Return | Read the first link byte into A and C using the Rec1stByteNC entry. |

<a id="q4F"></a>
## $4Fxx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$4F00](calls/4F.md#s4F00) | [1C:43C7](rom.md#p1C43C7) | `ContinueGetByte` | WikiTI | Return | Finish receiving one byte after the first sample of the link lines is already in A. Return the assembled byte in A and C. |
| [$4F03](calls/4F.md#s4F03) | [1C:443A](rom.md#p1C443A) | `RecAByteIO` | TI, TI SDK, Wilson | Return | Sample the link lines and receive a complete byte into A and C. |
| [$4F06](calls/4F.md#s4F06) | [1C:47AB](rom.md#p1C47AB) | `ReceiveVar` | WikiTI | Return | Accept an incoming variable, exchange transfer acknowledgments and store the value on the calculator. |
| [$4F09](calls/4F.md#s4F09) | [1C:4953](rom.md#p1C4953) | `ReceiveVarData2` | WikiTI | Return | Receive data for a variable that already exists and replace its value. |
| [$4F0C](calls/4F.md#s4F0C) | [1C:49A3](rom.md#p1C49A3) | `ReceiveVarData` | WikiTI | Return | Receive variable data and create the destination when needed. |
| [$4F0F](calls/4F.md#s4F0F) | [07:73AF](rom.md#p0773AF) | `SrchVLstUp` | TI, TI SDK, Wilson | Return | Search upward in the variable list from the name in OP1. |
| [$4F12](calls/4F.md#s4F12) | [07:7507](rom.md#p077507) | `SrchVLstDn` | TI, TI SDK, Wilson | Return | Search downward in the variable list from the name in OP1. |
| [$4F15](calls/4F.md#s4F15) | [1C:5A2B](rom.md#p1C5A2B) | `SendVariable` | WikiTI | Return | Send the requested variable, or send a rejection if its name cannot be found. |
| [$4F18](calls/4F.md#s4F18) | [1C:63AB](rom.md#p1C63AB) | `Get4BytesCursor` | WikiTI | Return | Read the four-byte packet header on the cursor-handling path and return the command in A. |
| [$4F1B](calls/4F.md#s4F1B) | [1C:63B8](rom.md#p1C63B8) | `Get4BytesNC` | WikiTI | Return | Read the four-byte packet header and return the command in A. Compare Get4BytesCursor at $4F18. |
| [$4F1E](calls/4F.md#s4F1E) | [1C:63F7](rom.md#p1C63F7) | `CompactReceivedElements` | Research | Return | Convert received ten-byte number records to the calculator’s nine-byte storage format. |
| [$4F21](calls/4F.md#s4F21) | [1C:644B](rom.md#p1C644B) | `SendDirectoryContents` | WikiTI | Transfer | Send free RAM and the directory of variables and applications. After the final acknowledgment, transfer control to the monitor. |
| [$4F24](calls/4F.md#s4F24) | [1C:4319](rom.md#p1C4319) | `SendReadyPacket` | WikiTI | Return | Send the ready command and read the peer’s acknowledgment. |
| [$4F27](calls/4F.md#s4F27) | [1C:6413](rom.md#p1C6413) | `RepackTenBytes` | Research | Return | Convert one incoming ten-byte record at HL to nine bytes, adjusting the exponent and omitting the extra byte. |
| [$4F2A](calls/4F.md#s4F2A) | [1C:66A1](rom.md#p1C66A1) | `ConditionalLinkTransfer` | Research | Return | Check whether to start a calculator-to-calculator transfer. One branch returns before sending anything. |
| [$4F2D](calls/4F.md#s4F2D) | [1C:66D6](rom.md#p1C66D6) | `TransferFieldSequence` | Research | [Debugger return](live.md#limits) | Send certificate fields to a linked calculator. The SDK image verifies the packet exchange but cannot establish the length of a populated certificate. |
| [$4F30](calls/4F.md#s4F30) | [1C:6861](rom.md#p1C6861) | `SendApplication` | WikiTI | [Full send](applications.md#sends) | Send the Flash application starting on page A to another calculator in 128-byte blocks. |
| [$4F33](calls/4F.md#s4F33) | [1C:697E](rom.md#p1C697E) | `SendOSHeader` | WikiTI | Return | Send the 256-byte OS header and exchange acknowledgments. |
| [$4F36](calls/4F.md#s4F36) | [1C:69F0](rom.md#p1C69F0) | `SendOSPage` | WikiTI | [Full send](applications.md#sends) | Send the OS page in A as 64 blocks of 256 bytes each. |
| [$4F39](calls/4F.md#s4F39) | [1C:6A9F](rom.md#p1C6A9F) | `SendOS` | WikiTI | [Full send](applications.md#sends) | Send the operating system over the link, including its header and final record, and wait for the receiver to acknowledge the end of transmission. |
| [$4F3C](calls/4F.md#s4F3C) | [1C:6968](rom.md#p1C6968) | `FlashWriteDisable` | WikiTI, Wilson | Return | Turn off Flash writes and preserve the caller’s main registers. |
| [$4F3F](calls/4F.md#s4F3F) | [1C:40D3](rom.md#p1C40D3) | `SendCmd` | WikiTI | Return | Send a link command with a payload and checksum. |
| [$4F42](calls/4F.md#s4F42) | [1C:6989](rom.md#p1C6989) | `StageOSPacket` | Research | Return | Assemble a block of OS data in RAM before SendOS transmits it. |
| [$4F45](calls/4F.md#s4F45) | [18:7F35](rom.md#p187F35) | `Disp` | TI, TI SDK, Wilson | Return | Prepare the display for output. In the test this enabled scrolling. |
| [$4F48](calls/4F.md#s4F48) | [1C:6BF6](rom.md#p1C6BF6) | `SendGetKeyPress` | WikiTI | Return | Send a keypress command with the key code in A. |
| [$4F4B](calls/4F.md#s4F4B) | [1C:6B88](rom.md#p1C6B88) | `RejectCommand` | WikiTI | Return | Check the link state when rejecting a command. |
| [$4F4E](calls/4F.md#s4F4E) | [1C:6B5F](rom.md#p1C6B5F) | `CheckLinkLines` | WikiTI | Return | Poll the link lines and compare their state with A. |
| [$4F51](calls/4F.md#s4F51) | [1B:768C](rom.md#p1B768C) | `GetHookByte` | WikiTI, Wilson | Return | Read the hook marker and prepare the address of the following byte as the callback entry. Z indicates a valid $83 marker. |
| [$4F54](calls/4F.md#s4F54) | [00:1944](rom.md#p001944) | `GetBytePaged` | WikiTI | Return | Fetch the byte at HL from another page into B and return the previous page in C. |
| [$4F57](calls/4F.md#s4F57) | [1B:76A8](rom.md#p1B76A8) | `cursorhook` | Wilson | Return | Dispatch the cursor hook or disable it if its page is invalid. |
| [$4F5A](calls/4F.md#s4F5A) | [1B:76EC](rom.md#p1B76EC) | `TryLibraryHook` | Research | Return | Check the Library hook and prepare to call it if its entry marker is valid. |
| [$4F5D](calls/4F.md#s4F5D) | [1B:76FB](rom.md#p1B76FB) | `TryRawKeyHook` | Research | Return | Check the RawKey hook before handing a low-level key event to an application. |
| [$4F60](calls/4F.md#s4F60) | [1B:78B7](rom.md#p1B78B7) | `EnableCursorHook` | WikiTI | Return | Register the Cursor hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F63](calls/4F.md#s4F63) | [1B:788B](rom.md#p1B788B) | `EnableLibraryHook` | WikiTI | Return | Register the Library hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F66](calls/4F.md#s4F66) | [1B:78C2](rom.md#p1B78C2) | `EnableRawKeyHook` | WikiTI | Return | Register the raw key hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F69](calls/4F.md#s4F69) | [1B:76B5](rom.md#p1B76B5) | `ClrCursorHook` | Wilson | Return | Disable the Cursor hook so the OS stops calling it when the event occurs. |
| [$4F6C](calls/4F.md#s4F6C) | [1B:76F6](rom.md#p1B76F6) | `ClearLibraryHook` | Research | Return | Stop calling the Library hook. Its saved address remains in RAM. |
| [$4F6F](calls/4F.md#s4F6F) | [1B:7753](rom.md#p1B7753) | `ClrRawKeyHook` | Wilson | Return | Disable the raw key hook so the OS stops calling it when the event occurs. |
| [$4F72](calls/4F.md#s4F72) | [1B:7988](rom.md#p1B7988) | `ResetHookBytes` | WikiTI | Return | Copy each registered hook’s page number into its saved page field. |
| [$4F75](calls/4F.md#s4F75) | [1B:7997](rom.md#p1B7997) | `AdjustAllHooks` | WikiTI | Return | Update saved hook pages after Flash pages move and invalidate hooks in the removed range. |
| [$4F78](calls/4F.md#s4F78) | [1B:76DA](rom.md#p1B76DA) | `getkeyhook` | Wilson | Return | Dispatch the keyboard hook or disable it if its page is invalid. |
| [$4F7B](calls/4F.md#s4F7B) | [1B:78A1](rom.md#p1B78A1) | `EnableGetCSCHook` | WikiTI | Return | Register the GetCSC hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F7E](calls/4F.md#s4F7E) | [1B:76E7](rom.md#p1B76E7) | `ClrGetKeyHook` | Wilson | Return | Disable the GetCSC hook so the OS stops calling it when the event occurs. |
| [$4F81](calls/4F.md#s4F81) | [1B:76CB](rom.md#p1B76CB) | `TryLinkActivityHook` | Research | Return | Check the LinkActivity hook before passing a link event to an application. |
| [$4F84](calls/4F.md#s4F84) | [1B:78AC](rom.md#p1B78AC) | `EnableLinkActivityHook` | WikiTI | Return | Register the Link Activity hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F87](calls/4F.md#s4F87) | [1B:76D5](rom.md#p1B76D5) | `ClearLinkActivityHook` | Research | Return | Stop calling the LinkActivity hook. Its saved address remains in RAM. |
| [$4F8A](calls/4F.md#s4F8A) | [1C:4277](rom.md#p1C4277) | `ReceiveShortVariableData` | Research | Return | Prepare to receive a short variable record into the link buffer. TI-OS rejects lengths of 15 bytes or more on this path. |
| [$4F8D](calls/4F.md#s4F8D) | [1B:7896](rom.md#p1B7896) | `EnableCatalog2Hook` | WikiTI | Return | Register the CATALOG 2 hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F90](calls/4F.md#s4F90) | [1B:76C6](rom.md#p1B76C6) | `ClearCatalog2Hook` | Research | Return | Stop calling the second CATALOG hook. Its saved address remains in RAM. |
| [$4F93](calls/4F.md#s4F93) | [1B:78D8](rom.md#p1B78D8) | `EnableLocalizeHook` | WikiTI | Return | Register the localization hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F96](calls/4F.md#s4F96) | [1B:7775](rom.md#p1B7775) | `ClearLocalizeHook` | Research | Return | Stop calling the localization hook. Its saved address remains in RAM. |
| [$4F99](calls/4F.md#s4F99) | [1B:78CD](rom.md#p1B78CD) | `EnableTokenHook` | WikiTI | Return | Register the Token hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F9C](calls/4F.md#s4F9C) | [1B:7762](rom.md#p1B7762) | `ClearTokenHook` | Wilson | Return | Disable the Token hook so the OS stops calling it when the event occurs. |
| [$4F9F](calls/4F.md#s4F9F) | [05:7450](rom.md#p057450) | `CompareMasked92C5` | Research | Return | Compare two flag bytes while ignoring bit 2 of the first. The meaning of that bit in this context remains uncertain. |
| [$4FA2](calls/4F.md#s4FA2) | [05:71EE](rom.md#p0571EE) | `ComparePlotType2` | Research | Return | Test whether the selected statistical plot has type 2. A returns the type number and Z reports a match. |
| [$4FA5](calls/4F.md#s4FA5) | [05:46C1](rom.md#p0546C1) | `EmitDecimalByte` | Research | Return | Display the value of an unsigned byte as decimal digits. |
| [$4FA8](calls/4F.md#s4FA8) | [00:1923](rom.md#p001923) | `Bit_VertSplit` | TI, TI SDK, WikiTI, Wilson | Return | Test whether the screen is split vertically. |
| [$4FAB](calls/4F.md#s4FAB) | [1B:78E3](rom.md#p1B78E3) | `EnableHomescreenHook` | WikiTI | Return | Register the home screen hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FAE](calls/4F.md#s4FAE) | [1B:778D](rom.md#p1B778D) | `DisableHomescreenHook` | WikiTI | Return | Disable the home screen hook so the OS stops calling it when the event occurs. |
| [$4FB1](calls/4F.md#s4FB1) | [1B:78EE](rom.md#p1B78EE) | `EnableWindowHook` | WikiTI | Return | Register the WINDOW hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FB4](calls/4F.md#s4FB4) | [1B:779F](rom.md#p1B779F) | `ClearWindowHook` | Research | Return | Stop calling the WINDOW hook. Its saved address remains in RAM. |
| [$4FB7](calls/4F.md#s4FB7) | [1B:78F9](rom.md#p1B78F9) | `EnableGraphHook` | WikiTI | Return | Register the Graph hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FBA](calls/4F.md#s4FBA) | [1B:77AF](rom.md#p1B77AF) | `ClearGraphHook` | Research | Return | Stop calling the graph hook. Its saved address remains in RAM. |
| [$4FBD](calls/4F.md#s4FBD) | [03:4A97](rom.md#p034A97) | `CommitWindowEdit` | Research | Return | Finish editing a WINDOW value and close the field. |
| [$4FC0](calls/4F.md#s4FC0) | [03:4AFA](rom.md#p034AFA) | `RenderWindowValue` | Research | Return | Format a graph window setting for display, allowing the localization hook to change its presentation. |
| [$4FC3](calls/4F.md#s4FC3) | [03:571C](rom.md#p03571C) | `InitializeWindowContext` | Research | [UI return](live.md#monitor) | Open the WINDOW editor so the user can view or change the graphing range. |
| [$4FC6](calls/4F.md#s4FC6) | [00:1F94](rom.md#p001F94) | `DelVarArc` | TI, TI SDK, WikiTI, Wilson | Return | Delete a variable using its Symbol Table and data pointers. The RAM case removes both records. |
| [$4FC9](calls/4F.md#s4FC9) | [00:1FC6](rom.md#p001FC6) | `DelVarNoArc` | TI, TI SDK, Wilson | Return | Delete a RAM variable and its Symbol Table entry. |
| [$4FCC](calls/4F.md#s4FCC) | [18:4893](rom.md#p184893) | `SetAllPlots` | TI, TI SDK, Wilson | Return | Set the low four option bits of all three statistical plot records from B. |
| [$4FCF](calls/4F.md#s4FCF) | [1B:7904](rom.md#p1B7904) | `EnableYEquHook` | WikiTI | Return | Register the Y= editor hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FD2](calls/4F.md#s4FD2) | [1B:77C1](rom.md#p1B77C1) | `ClearYEquHook` | Research | Return | Stop calling the Y= editor hook. Its saved address remains in RAM. |
| [$4FD5](calls/4F.md#s4FD5) | [06:6ABA](rom.md#p066ABA) | `JForceYEqu` | WikiTI | [UI return](live.md#monitor) | Switch to the Y= editor after resetting the history position and cursor column. |
| [$4FD8](calls/4F.md#s4FD8) | [07:66F0](rom.md#p0766F0) | `Arc_Unarc` | TI, TI SDK, WikiTI, Wilson | Return | Move a variable between RAM and the archive using the mode selected by this entry. The variable’s current location determines the direction. |
| [$4FDB](calls/4F.md#s4FDB) | [07:65B6](rom.md#p0765B6) | `ArchiveVar` | WikiTI | Return | Move a variable from RAM to the Flash archive, preserving its value and freeing the RAM it occupied. |
| [$4FDE](calls/4F.md#s4FDE) | [07:6695](rom.md#p076695) | `UnarchiveVar` | WikiTI | Return | Restore an archived variable to RAM and mark the old Flash record inactive. |
| [$4FE1](calls/4F.md#s4FE1) | [1B:5679](rom.md#p1B5679) | `ResDialogKeyOverride` | WikiTI | Return | Clear the pending key controls at $8A18. The other entry named ResDialogKeyOverride at $4C18 changes a different flag. |
| [$4FE4](calls/4F.md#s4FE4) | [1B:790F](rom.md#p1B790F) | `EnableFontHook` | WikiTI | Return | Register the Font hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FE7](calls/4F.md#s4FE7) | [1B:77D2](rom.md#p1B77D2) | `ClrFontHook` | Wilson | Return | Disable the Font hook so the OS stops calling it when the event occurs. |
| [$4FEA](calls/4F.md#s4FEA) | [1B:791A](rom.md#p1B791A) | `EnableRegraphHook` | WikiTI | Return | Register the Regraph hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FED](calls/4F.md#s4FED) | [1B:77F4](rom.md#p1B77F4) | `ClearRegraphHook` | Research | Return | Stop calling the regraph hook. Its saved address remains in RAM. |
| [$4FF0](calls/4F.md#s4FF0) | [1B:77E7](rom.md#p1B77E7) | `RunGraphingHook` | WikiTI | Return | Dispatch the graphing hook or disable it if its page is invalid. |
| [$4FF3](calls/4F.md#s4FF3) | [1B:7925](rom.md#p1B7925) | `EnableTraceHook` | WikiTI | Return | Register the TRACE hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FF6](calls/4F.md#s4FF6) | [1B:77E2](rom.md#p1B77E2) | `ClearTraceHook` | Research | Return | Stop calling the TRACE hook. Its saved address remains in RAM. |
| [$4FF9](calls/4F.md#s4FF9) | [1B:77D7](rom.md#p1B77D7) | `RunTracerHook` | WikiTI | Return | Dispatch the trace hook or disable it if its page is invalid. |
| [$4FFC](calls/4F.md#s4FFC) | [02:69C1](rom.md#p0269C1) | `EvaluateNumericalDerivative` | Research | Return | Estimate the derivative of the expression on the Floating Point Stack with respect to the variable named in OP1. Return the slope in OP1. |
| [$4FFF](calls/4F.md#s4FFF) | [02:69D1](rom.md#p0269D1) | `PolarDerivativeComponents` | Research | Return | Compute the derivatives of the Cartesian coordinates of a polar curve with respect to θ. |

<a id="q50"></a>
## $50xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$5002](calls/50.md#s5002) | [01:663C](rom.md#p01663C) | `JForceGraphNoKey` | TI, TI SDK, Wilson | [Monitor](live.md#monitor) | Switch to the graph context without supplying a key. |
| [$5005](calls/50.md#s5005) | [01:663E](rom.md#p01663E) | `JForceGraphKey` | TI, TI SDK, Wilson | [Monitor](live.md#monitor) | Switch to the graph context with a pending key. |
| [$5008](calls/50.md#s5008) | [00:0876](rom.md#p000876) | `PowerOff` | WikiTI, Wilson | [Monitor](live.md#monitor) | Put the calculator to sleep when the power flags permit it. ON wakes it and restores keyboard interaction. |
| [$500B](calls/50.md#s500B) | [06:4987](rom.md#p064987) | `GetKeyRetOff` | WikiTI, Wilson | Return | Read a key through the entry that handles the OFF key. |
| [$500E](calls/50.md#s500E) | [00:1A4F](rom.md#p001A4F) | `FindGroupSym` | WikiTI | Return | Look up a group in the Symbol Table and set carry if absent. |
| [$5011](calls/50.md#s5011) | [00:19CC](rom.md#p0019CC) | `FillBasePageTable` | WikiTI | Return | Build a table that maps Flash pages to their application’s first page. |
| [$5014](calls/50.md#s5014) | [1D:65DC](rom.md#p1D65DC) | `ArcChk` | WikiTI, Wilson | Return | Recalculate the free space in the Flash archive, accounting for installed applications. |
| [$5017](calls/50.md#s5017) | [1D:6B61](rom.md#p1D6B61) | `FlashToRam` | TI, TI SDK, Wilson | Return | Copy a block of Flash into RAM at DE. |
| [$501A](calls/50.md#s501A) | [1C:6E15](rom.md#p1C6E15) | `LoadDEIndPaged` | TI, TI SDK, Wilson | Return | Read a little-endian word from B:HL into DE and leave HL pointing at the high byte. |
| [$501D](calls/50.md#s501D) | [00:01E3](rom.md#p0001E3) | `LoadCIndPaged` | TI, TI SDK, Wilson | Return | Read one byte from B:HL into C. |
| [$5020](calls/50.md#s5020) | [00:2499](rom.md#p002499) | `SetupPagedPtr` | TI, TI SDK, Wilson | Return | Initialize a buffered reader with a source page and address. |
| [$5023](calls/50.md#s5023) | [00:24A8](rom.md#p0024A8) | `PagedGet` | TI, TI SDK, Wilson | Return | Return the next byte from the paged reader, refilling its 16-byte buffer when necessary. |
| [$5026](calls/50.md#s5026) | [1B:7930](rom.md#p1B7930) | `EnableParserHook` | WikiTI | Return | Register the Parser hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5029](calls/50.md#s5029) | [1B:7806](rom.md#p1B7806) | `ClearParserHook` | Wilson | Return | Disable the Parser hook so the OS stops calling it when the event occurs. |
| [$502C](calls/50.md#s502C) | [1B:793B](rom.md#p1B793B) | `EnableAppChangeHook` | WikiTI | Return | Register the application change hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$502F](calls/50.md#s502F) | [1B:7818](rom.md#p1B7818) | `ClearAppChangeHook` | Wilson | Return | Disable the App Change hook so the OS stops calling it when the event occurs. |
| [$5032](calls/50.md#s5032) | [1B:7946](rom.md#p1B7946) | `EnableGraphicsHook` | WikiTI | Return | Register the Graphics hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5035](calls/50.md#s5035) | [1B:782A](rom.md#p1B782A) | `ClearGraphicsHook` | Research | Return | Stop calling the graphics hook. Its saved address remains in RAM. |
| [$5038](calls/50.md#s5038) | [04:4165](rom.md#p044165) | `PointWithoutHook` | Research | Return | Plot a point without invoking the graphics hook again. A hook can use this path to draw the point itself. |
| [$503B](calls/50.md#s503B) | [04:4037](rom.md#p044037) | `ILineNoHook` | WikiTI | Return | Draw a line between integer graph coordinates without invoking the line hook. |
| [$503E](calls/50.md#s503E) | [03:5A56](rom.md#p035A56) | `WindowCoordinateCalculation` | Research | Return | Calculate a graph quantity using the window settings and values on the Floating Point Stack. The full argument list is still unknown. |
| [$5041](calls/50.md#s5041) | [07:5595](rom.md#p075595) | `DeleteTempPrograms` | WikiTI | Return | Check the temporary program cleanup flag and handle pending cleanup. |
| [$5044](calls/50.md#s5044) | [1B:7951](rom.md#p1B7951) | `EnableCatalog1Hook` | WikiTI | Return | Register the CATALOG 1 hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5047](calls/50.md#s5047) | [1B:7843](rom.md#p1B7843) | `ClearCatalog1Hook` | Research | Return | Stop calling the first CATALOG hook. Its saved address remains in RAM. |
| [$504A](calls/50.md#s504A) | [1B:795C](rom.md#p1B795C) | `EnableHelpHook` | WikiTI | Return | Register the Help hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$504D](calls/50.md#s504D) | [1B:7855](rom.md#p1B7855) | `ClearHelpHook` | Research | Return | Stop calling the Help hook. Its saved address remains in RAM. |
| [$5050](calls/50.md#s5050) | [07:5FD2](rom.md#p075FD2) | `DisplayCatalogEnd` | WikiTI | Return | Restore the CATALOG display and cursor at the end of the list. |
| [$5053](calls/50.md#s5053) | [19:5D0C](rom.md#p195D0C) | `CheckIndexedEntry` | Research | Return | Check whether A selects an available entry. If the index is outside the table, return with carry clear. |
| [$5056](calls/50.md#s5056) | [07:5E2F](rom.md#p075E2F) | `ReadCatalogWord` | Research | Return | Read a word from the current CATALOG position after giving the hooks a chance to redirect the lookup. |
| [$5059](calls/50.md#s5059) | [1B:76BA](rom.md#p1B76BA) | `TryCatalog2Hook` | Research | Return | Check the second CATALOG hook before calling its application code. |
| [$505C](calls/50.md#s505C) | [1B:782F](rom.md#p1B782F) | `RunCatalog1Hook` | WikiTI | Return | Dispatch the first CATALOG hook or disable it if its page is invalid. |
| [$505F](calls/50.md#s505F) | [19:521C](rom.md#p19521C) | `RedrawMenuAtCursor` | Research | Return | Redraw the menu selection using the cursor’s row relative to the top of the menu. |
| [$5062](calls/50.md#s5062) | [19:5209](rom.md#p195209) | `PrepareMenuRows` | Research | Return | Choose the starting row for a menu according to its identifier. |
| [$5065](calls/50.md#s5065) | [19:52E3](rom.md#p1952E3) | `DispMenuTitle` | TI | Return | Print the title of the selected menu. |
| [$5068](calls/50.md#s5068) | [19:5C21](rom.md#p195C21) | `ConditionalGraphRestore` | Research | Return | Check the current graph and display flags to decide whether a redraw is needed. |
| [$506B](calls/50.md#s506B) | [1B:7967](rom.md#p1B7967) | `EnablecxRedispHook` | WikiTI | Return | Register the context redisplay hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$506E](calls/50.md#s506E) | [1B:7865](rom.md#p1B7865) | `ClearcxRedispHook` | Research | Return | Stop calling the context redisplay hook. Its saved address remains in RAM. |
| [$5071](calls/50.md#s5071) | [04:61A5](rom.md#p0461A5) | `BufCpy` | TI, TI SDK, Wilson | Return | Copy a 768-byte display buffer to the LCD. |
| [$5074](calls/50.md#s5074) | [04:6176](rom.md#p046176) | `BufClr` | TI, TI SDK, Wilson | Return | Clear a 768-byte display buffer starting at HL. |
| [$5077](calls/50.md#s5077) | [02:59E0](rom.md#p0259E0) | `UnaryOperandDispatch` | Research | Return | Apply a one-argument operation to OP1 after checking its data type. This entry starts inside UnOPExec. |
| [$507A](calls/50.md#s507A) | [02:5030](rom.md#p025030) | `BinaryOperandDispatch` | Research | Return | Prepare two operands for a binary operation, taking one from the stack and checking both types. This entry starts inside BinOPExec. |
| [$507D](calls/50.md#s507D) | [1C:6307](rom.md#p1C6307) | `SaveLinkDisplayState` | Research | Return | Save the text screen before TI-OS displays an incoming variable transfer. |
| [$5080](calls/50.md#s5080) | [1C:4855](rom.md#p1C4855) | `DisplayVarInfo` | WikiTI | Return | Display information about a variable and restore the saved cursor row. |
| [$5083](calls/50.md#s5083) | [1B:7972](rom.md#p1B7972) | `EnableMenuHook` | WikiTI | Return | Register the Menu hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5086](calls/50.md#s5086) | [1B:7877](rom.md#p1B7877) | `ClearMenuHook` | Wilson | Return | Disable the Menu hook so the OS stops calling it when the event occurs. |
| [$5089](calls/50.md#s5089) | [06:7E67](rom.md#p067E67) | `GetBCOffsetIX` | WikiTI | Return | Read the byte at IX plus BC into A without changing IX. |
| [$508C](calls/50.md#s508C) | [05:7970](rom.md#p057970) | `ReadIXPlusBC` | Research | Return | Read the byte at IX plus BC into A, leaving IX unchanged. |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | `ForceFullScreen` | TI, TI SDK, WikiTI, Wilson | Return | Leave split-screen mode and request a full-screen redraw. |
| [$5092](calls/50.md#s5092) | [1C:428B](rom.md#p1C428B) | `GetVariableData` | WikiTI | Return | Receive variable data into the saved destination buffer and check its checksum. |
| [$5095](calls/50.md#s5095) | [1D:5240](rom.md#p1D5240) | `FindSwapSector` | WikiTI | Return | Search Flash for the swap sector or an erased sector to use in its place. |
| [$5098](calls/50.md#s5098) | [1D:49D0](rom.md#p1D49D0) | `CopyFlashPage` | WikiTI | Return | Start copying one Flash page to another. |
| [$509B](calls/50.md#s509B) | [1D:4A37](rom.md#p1D4A37) | `FindAppNumPages` | TI, TI SDK, Wilson | Return | Read the number of pages occupied by a Flash application into C. An erased page returns zero. |
| [$509E](calls/50.md#s509E) | [00:2472](rom.md#p002472) | `HLMinus5` | WikiTI | Return | Subtract five from HL. |
| [$50A1](calls/50.md#s50A1) | [1C:4135](rom.md#p1C4135) | `SendArcPacket` | WikiTI | Return | Send an archive transfer packet with its length and checksum. |
| [$50A4](calls/50.md#s50A4) | [04:45A5](rom.md#p0445A5) | `ForceGraphKeypress` | WikiTI | Return | Process a supplied key in the graph context. |
| [$50A7](calls/50.md#s50A7) | [04:452C](rom.md#p04452C) | `ImmediateReturn` | Research | Return | Return immediately on OS 1.16. This entry has no observed effect on the caller’s data. |
| [$50AA](calls/50.md#s50AA) | [06:559F](rom.md#p06559F) | `FormBase` | TI, TI SDK, Wilson | Return | Format a number for display in the chosen base and field width. |
| [$50AD](calls/50.md#s50AD) | [06:55C5](rom.md#p0655C5) | `FormatBaseContinuation` | Research | Return | Continue formatting a number using the stack frame created by FormBase. |
| [$50B0](calls/50.md#s50B0) | [1C:7212](rom.md#p1C7212) | `IsFragmented` | WikiTI | Return | Check the application area for gaps between occupied pages. |
| [$50B3](calls/50.md#s50B3) | [00:0AF6](rom.md#p000AF6) | `Chk_Batt_Low` | TI, TI SDK, WikiTI, Wilson | Return | Check the battery level and update the low-battery flag. |
| [$50B6](calls/50.md#s50B6) | [00:0AF3](rom.md#p000AF3) | `DelayedBatteryCheck` | Research | Return | Delay the battery check while repeatedly reading and writing the first byte of RAM. |
| [$50B9](calls/50.md#s50B9) | [07:66F4](rom.md#p0766F4) | `Arc_Unarc2` | WikiTI | Return | Toggle the variable named in OP1 between RAM and the Flash archive. |
| [$50BC](calls/50.md#s50BC) | [07:597E](rom.md#p07597E) | `GetAppBasePage` | WikiTI, Wilson | Return | Return the application base page from the page table indexed by A. |
| [$50BF](calls/50.md#s50BF) | [00:0BA9](rom.md#p000BA9) | `SetExSpeed` | TI, TI SDK, Wilson | Return | Request a change in execution speed. The standard TI-83 Plus retained A for both requests. |
| [$50C2](calls/50.md#s50C2) | [07:5A51](rom.md#p075A51) | `RestorePromptDisplayState` | Research | Return | Restore the display, cursor and edit position after a prompt. |
| [$50C5](calls/50.md#s50C5) | [19:72C7](rom.md#p1972C7) | `GroupAllVars` | WikiTI | [UI return](live.md#monitor) | Open the group creation interface to copy selected variables into a named group. |
| [$50C8](calls/50.md#s50C8) | [19:7299](rom.md#p197299) | `UngroupVar` | WikiTI | Return | Look up the named group before extracting its variables. |
| [$50CB](calls/50.md#s50CB) | [1D:76C6](rom.md#p1D76C6) | `PrepareFlashOperation` | Research | [Link error](live.md#limits) | Receive numbered link blocks into a 256-byte buffer. C controls the initial retry count. The successful request format is still unknown. |
| [$50CE](calls/50.md#s50CE) | [1B:797D](rom.md#p1B797D) | `EnableSilentLinkHook` | WikiTI | Return | Register the Silent Link hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$50D1](calls/50.md#s50D1) | [1B:7886](rom.md#p1B7886) | `ResSilentLink` | WikiTI | Return | Clear the silent link flag. |
| [$50D4](calls/50.md#s50D4) | [1A:636D](rom.md#p1A636D) | `TwoVarSet` | TI, TI SDK, Wilson | Return | Compute statistics for two sets of observations. |
| [$50D7](calls/50.md#s50D7) | [18:6E69](rom.md#p186E69) | `DispatchParserTable` | Research | [Program result](live.md#programs) | Select the TI-BASIC command handler for a parsed token. Disp and the first stage of Z-Test use this entry. |
| [$50DA](calls/50.md#s50DA) | [18:6FE2](rom.md#p186FE2) | `DispatchParserSubtable` | Research | [Program result](live.md#programs) | Dispatch the next stage of a TI-BASIC command. For Z-Test this passes the argument count to the statistics code. |
| [$50DD](calls/50.md#s50DD) | [07:766F](rom.md#p07766F) | `GetSysInfo` | TI, TI SDK, WikiTI, Wilson | Return | Assemble the nine-byte system information record. |
| [$50E0](calls/50.md#s50E0) | [00:2513](rom.md#p002513) | `NZIf83Plus` | TI, TI SDK, WikiTI, Wilson | Return | Test the hardware model and return NZ on the TI-83 Plus. |
| [$50E3](calls/50.md#s50E3) | [1D:79A4](rom.md#p1D79A4) | `LinkStatus` | WikiTI | Return | Check whether the link is idle. |
| [$50E6](calls/50.md#s50E6) | [1D:7C9C](rom.md#p1D7C9C) | `BranchOnVariableRequest` | Research | Return | Check the state of a link request or look up the requested variable, depending on A. |
| [$50E9](calls/50.md#s50E9) | [1C:707F](rom.md#p1C707F) | `KeyboardGetKey` | WikiTI | Return | Check for a key from the external keyboard. The idle link returned zero. |

<a id="q80"></a>
## $80xx

| Selector | ROM | Name | Provenance | Result | Purpose |
|---|---|---|---|---|---|
| [$8018](calls/80.md#s8018) | [1F:64A1](rom.md#p1F64A1) | `MD5Final` | WikiTI, Wilson | Return | Finish an MD5 calculation and produce the message digest. |
| [$801B](calls/80.md#s801B) | [1F:664B](rom.md#p1F664B) | `RSAValidate` | WikiTI, Wilson | Return | Perform the boot code’s RSA validation calculation. |
| [$801E](calls/80.md#s801E) | [1F:6A1C](rom.md#p1F6A1C) | `BigNumCompare` | WikiTI | Return | Compare two length-prefixed integers at DE and HL. |
| [$8021](calls/80.md#s8021) | [1F:4BDB](rom.md#p1F4BDB) | `WriteAByte` | WikiTI, Wilson | [Archive return](live.md#archive) | Write byte B to the Flash address in A:DE. The archive manager uses this to update the status of a stored variable. |
| [$8024](calls/80.md#s8024) | [1F:4B6F](rom.md#p1F4B6F) | `EraseFlash` | WikiTI, Wilson | [GarbageCollect](live.md#collect) | Erase Flash storage. During garbage collection TI-OS uses this to reclaim space occupied by deleted archive records. |
| [$8027](calls/80.md#s8027) | [1F:4C90](rom.md#p1F4C90) | `FindFirstCertificateField` | WikiTI | Return | Locate the first field in the calculator certificate. |
| [$802A](calls/80.md#s802A) | [1F:4CDE](rom.md#p1F4CDE) | `ZeroToCertificate` | WikiTI, Wilson | Checkpoint | Prepare to write zero to a certificate location. |
| [$802D](calls/80.md#s802D) | [1F:4C7F](rom.md#p1F4C7F) | `GetCertificateEnd` | WikiTI, Wilson | Return | Locate the end of the calculator certificate. |
| [$8030](calls/80.md#s8030) | [1F:4DC1](rom.md#p1F4DC1) | `FindGroupedField` | WikiTI | Return | Find a field within a group and return its payload address and size. |
| [$8033](calls/80.md#s8033) | [1F:47BE](rom.md#p1F47BE) | `WowWhatAnIncrediblyUsefulBCall` | WikiTI | Return | Return immediately without changing the main registers. |
| [$8036](calls/80.md#s8036) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Research | Return | Return immediately on boot 1.00. No operation has been identified for this slot. |
| [$8039](calls/80.md#s8039) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Research | Return | Return immediately on boot 1.00. No operation has been identified for this slot. |
| [$803C](calls/80.md#s803C) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Research | Return | Return immediately on boot 1.00. No operation has been identified for this slot. |
| [$803F](calls/80.md#s803F) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Research | Return | Return immediately on boot 1.00. No operation has been identified for this slot. |
| [$8042](calls/80.md#s8042) | [1F:68E0](rom.md#p1F68E0) | `Mult8By8` | WikiTI, Wilson | Return | Multiply A by E and return the product in HL. |
| [$8045](calls/80.md#s8045) | [1F:68E2](rom.md#p1F68E2) | `Mult16By8` | WikiTI, Wilson | Return | Multiply DE by A and return the low word in HL. |
| [$8048](calls/80.md#s8048) | [1F:69CD](rom.md#p1F69CD) | `Div16By8` | WikiTI, Wilson | Return | Divide a 16-bit dividend by an eight-bit divisor, returning the quotient in DE and the remainder in HL. |
| [$804B](calls/80.md#s804B) | [1F:69CF](rom.md#p1F69CF) | `Divide16By16` | WikiTI | Return | Divide two unsigned 16-bit integers, returning the quotient in DE and the remainder in HL. |
| [$804E](calls/80.md#s804E) | [1F:486C](rom.md#p1F486C) | `InspectBootFields` | Research | [Debugger return](live.md#limits) | Inspect certificate fields during link processing and return a status. The meaning of the status with a populated certificate is still unknown. |
| [$8051](calls/80.md#s8051) | [1F:47BF](rom.md#p1F47BF) | `LoadAIndPaged` | WikiTI, Wilson | Return | Read a byte from Flash page A at HL into A. |
| [$8054](calls/80.md#s8054) | [1F:47D7](rom.md#p1F47D7) | `FlashToRAM2` | WikiTI | Return | Copy BC bytes from Flash at A:HL into RAM. |
| [$8057](calls/80.md#s8057) | [1F:4C70](rom.md#p1F4C70) | `GetCertificateStart` | WikiTI, Wilson | Return | Locate the start of the active certificate. |
| [$805A](calls/80.md#s805A) | [1F:4CE7](rom.md#p1F4CE7) | `GetFieldSize` | WikiTI, Wilson | Return | Decode a field’s length into BC and advance HL over the length descriptor. |
| [$805D](calls/80.md#s805D) | [1F:4D32](rom.md#p1F4D32) | `FindSubField` | WikiTI | Return | Search for a nested field and return the address of its header. |
| [$8060](calls/80.md#s8060) | [1F:4D76](rom.md#p1F4D76) | `EraseCertificateSector` | WikiTI, Wilson | Return | Check whether to erase the certificate sector. Only the no-erase path was tested. |
| [$8063](calls/80.md#s8063) | [1F:4ABC](rom.md#p1F4ABC) | `CheckHeaderKey` | WikiTI | Return | Check the identifying field of a header and report a missing tag. |
| [$8066](calls/80.md#s8066) | [1F:4EDD](rom.md#p1F4EDD) | `FindNestedField0310` | Research | Return | Look for a nested certificate field of type $0310 and skip further processing when it is absent. |
| [$8069](calls/80.md#s8069) | [1F:4E37](rom.md#p1F4E37) | `InspectField0300` | Research | Return | Inspect the certificate’s $0300 field and use the nested lookup at $8066. |
| [$806C](calls/80.md#s806C) | [1F:7509](rom.md#p1F7509) | `Load_LFontV2` | WikiTI | Return | Load a large-font glyph from the boot font table using a byte offset. |
| [$806F](calls/80.md#s806F) | [1F:7509](rom.md#p1F7509) | `Load_LFontV` | WikiTI | Return | Build a large-font character record from the boot font table. |
| [$8072](calls/80.md#s8072) | [1F:5B48](rom.md#p1F5B48) | `ReceiveOS` | WikiTI | [OS installed](live.md#update) | Check the battery and receive OS update blocks over the link. After a successful transfer the calculator powers off. A receive error displays restart instructions. |
| [$8075](calls/80.md#s8075) | [1F:4F74](rom.md#p1F4F74) | `FindOSHeaderSubField` | WikiTI | Return | Find a field in the OS header and return its header address. |
| [$8078](calls/80.md#s8078) | [1F:4C88](rom.md#p1F4C88) | `FindNextCertificateField` | WikiTI | Return | Skip the current certificate field and search for the next matching field. |
| [$807B](calls/80.md#s807B) | [1F:59FE](rom.md#p1F59FE) | `GetByteOrBoot` | WikiTI | Return | Receive a link byte into A and C on the boot path. |
| [$807E](calls/80.md#s807E) | [1F:435B](rom.md#p1F435B) | `GetCalcSerial` | WikiTI | Return | Look up the calculator serial number in the certificate. The debugger image has no active certificate. |
| [$8081](calls/80.md#s8081) | [1F:5D05](rom.md#p1F5D05) | `ReceiveOSContinuation` | Research | [RTS replay](live.md#rts) | Handle an incoming certificate request. In the live test TI-OS replied Clear to Send. An isolated call with Flash locked took the shutdown path. |
| [$8084](calls/80.md#s8084) | [1F:4B63](rom.md#p1F4B63) | `EraseFlashPage` | WikiTI, Wilson | Return | Check the requested Flash page before preparing an erase. |
| [$8087](calls/80.md#s8087) | [1F:4BE2](rom.md#p1F4BE2) | `WriteFlashUnsafe` | WikiTI, Wilson | [Archive return](live.md#archive) | Copy BC bytes from RAM at HL to Flash at A:DE. The archive manager uses this for the length, variable descriptor and value. |
| [$808A](calls/80.md#s808A) | [1F:4419](rom.md#p1F4419) | `DispBootVer` | WikiTI | Return | Print the boot version on the display. |
| [$808D](calls/80.md#s808D) | [1F:642A](rom.md#p1F642A) | `MD5Init` | WikiTI, Wilson | Return | Initialize the MD5 calculation and clear the message length. |
| [$8090](calls/80.md#s8090) | [1F:6444](rom.md#p1F6444) | `MD5Update` | WikiTI, Wilson | Return | Feed a block of message bytes into the MD5 calculation. |
| [$8093](calls/80.md#s8093) | [1F:5183](rom.md#p1F5183) | `MarkOSInvalid` | WikiTI | [TI transfer return](live.md#update) | Mark the OS invalid as an update begins. The observed call returned during reception of the first block. |
| [$8096](calls/80.md#s8096) | [1F:4A8C](rom.md#p1F4A8C) | `FindAppKeyHeader` | Research | Return | Find a certificate key header matching the application on Flash page A. Both searches returned NZ on the SDK image. |
| [$8099](calls/80.md#s8099) | [1F:516B](rom.md#p1F516B) | `MarkOSValid` | WikiTI | [TI transfer return](live.md#update) | Mark the newly received OS valid before acknowledging completion and powering off. |
| [$809C](calls/80.md#s809C) | [1F:5240](rom.md#p1F5240) | `CheckOSValidated` | WikiTI, Wilson | Return | Read the OS validation status from the certificate. |
| [$809F](calls/80.md#s809F) | [1F:52E1](rom.md#p1F52E1) | `SetupAppPubKey` | WikiTI, Wilson | Return | Load the public key used for application verification. |
| [$80A2](calls/80.md#s80A2) | [1F:6A75](rom.md#p1F6A75) | `SigModR` | WikiTI, Wilson | Return | Perform the modular arithmetic step of signature verification. |
| [$80A5](calls/80.md#s80A5) | [1F:6A8F](rom.md#p1F6A8F) | `TransformHash` | WikiTI, Wilson | [TI transfer return](live.md#update) | Prepare the message digest for the boot code’s signature check. |
| [$80A8](calls/80.md#s80A8) | [1F:524D](rom.md#p1F524D) | `IsAppFreeware` | WikiTI | Return | Test whether the application identifier matches the freeware designation. |
| [$80AB](calls/80.md#s80AB) | [1F:4F66](rom.md#p1F4F66) | `FindAppHeaderSubField` | WikiTI | Return | Find a nested field in an application header. |
| [$80AE](calls/80.md#s80AE) | [1F:531B](rom.md#p1F531B) | `ProcessBootFieldRange` | Research | [Debugger return](live.md#limits) | Process a group of certificate fields. The About screen can reach this code after checking the calculator serial number and another field. |
| [$80B1](calls/80.md#s80B1) | [1F:68F5](rom.md#p1F68F5) | `Div32By16` | WikiTI, Wilson | Return | Divide the unsigned 32-bit number in OP1 by DE and store the quotient in OP1. |
| [$80B4](calls/80.md#s80B4) | [1F:4D95](rom.md#p1F4D95) | `ScanTaggedFields` | Research | Return | Walk the fields in a paged record until the requested type is found. Z indicates a match and HL points to its header. |
| [$80B7](calls/80.md#s80B7) | [1F:4670](rom.md#p1F4670) | `GetBootVer` | WikiTI | Return | Return the boot major and minor version numbers in A and B. |
| [$80BA](calls/80.md#s80BA) | [1F:4675](rom.md#p1F4675) | `GetHWVer` | WikiTI | Return | Report the hardware revision in A. |
| [$80BD](calls/80.md#s80BD) | [1F:5A89](rom.md#p1F5A89) | `XorA` | WikiTI | Return | Clear the accumulator with XOR A. |
| [$80C0](calls/80.md#s80C0) | [1F:6654](rom.md#p1F6654) | `bignumpowermod17` | WikiTI, Wilson | Return | Compute a modular power with exponent 17. |
| [$80C3](calls/80.md#s80C3) | [1F:5FFA](rom.md#p1F5FFA) | `ProdNrPart1` | WikiTI | Return | Read a two-byte value from the boot page into DE, high byte first. The purpose of this value is still unknown. |
| [$80C6](calls/80.md#s80C6) | [1F:4BD6](rom.md#p1F4BD6) | `WriteAByteSafe` | WikiTI | Return | Check the destination page before a single-byte Flash write. |
| [$80C9](calls/80.md#s80C9) | [1F:4BCF](rom.md#p1F4BCF) | `WriteFlash` | WikiTI, Wilson | Return | Check the destination page before writing a block to Flash. |
| [$80CC](calls/80.md#s80CC) | [1F:53AC](rom.md#p1F53AC) | `SetupDateStampPubKey` | WikiTI | Return | Load the public key used for date stamp verification. |
| [$80CF](calls/80.md#s80CF) | [1F:4678](rom.md#p1F4678) | `SetFlashLowerBound` | WikiTI, Wilson | Return | Check a proposed lower bound for the Flash area against the allowed range. |
| [$80D2](calls/80.md#s80D2) | [1F:55AE](rom.md#p1F55AE) | `LowBatteryBoot` | WikiTI | [Shutdown](live.md#battery) | Display a battery replacement warning during boot, wait for a key or 100 scans, then power off. |
