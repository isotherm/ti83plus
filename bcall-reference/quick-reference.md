# BCALL quick reference

[Detailed reference](README.md) · [Terminology](terminology.md) · [Open questions](review.md) · [Application tests](applications.md)

Find a task or RAM name on this page, then follow the selector for inputs, examples and evidence. The ROM address opens the callers of that implementation on OS 1.16 and boot 1.00. Names without a source label are inferred.

The result column describes the strongest checked exit for the listed test cases. A return can still have untested branches. A transfer can be the intended result, for instance when the monitor takes over. A checkpoint confirms behavior only up to a particular instruction.

[$40xx](quick-reference.md#q40) · [$41xx](quick-reference.md#q41) · [$42xx](quick-reference.md#q42) · [$43xx](quick-reference.md#q43) · [$44xx](quick-reference.md#q44) · [$45xx](quick-reference.md#q45) · [$46xx](quick-reference.md#q46) · [$47xx](quick-reference.md#q47) · [$48xx](quick-reference.md#q48) · [$49xx](quick-reference.md#q49) · [$4Axx](quick-reference.md#q4A) · [$4Bxx](quick-reference.md#q4B) · [$4Cxx](quick-reference.md#q4C) · [$4Dxx](quick-reference.md#q4D) · [$4Exx](quick-reference.md#q4E) · [$4Fxx](quick-reference.md#q4F) · [$50xx](quick-reference.md#q50) · [$80xx](quick-reference.md#q80)

<a id="q40"></a>
## $40xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4000](calls/40.md#s4000) | [00:25CF](rom.md#p0025CF) | `_JErrorNo` | Error handler | Resume error processing with the saved error number and restore the caller’s stack state. |
| [$4003](calls/40.md#s4003) | [1B:77C6](rom.md#p1B77C6) | `FontHook` | Return | Check the font hook before drawing a character. |
| [$4006](calls/40.md#s4006) | [1B:7767](rom.md#p1B7767) | `LocalizeHook` | Return | Check the localization hook used to translate displayed text. |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | `_LdHLind` | Return | Read a little-endian word from the address in HL and put it in HL. |
| [$400C](calls/40.md#s400C) | [00:1996](rom.md#p001996) | `_CpHLDE` | Return | Compare HL with DE as unsigned words. Carry means HL is smaller and Z means they are equal. |
| [$400F](calls/40.md#s400F) | [00:01AD](rom.md#p0001AD) | `_DivHLBy10` | Return | Divide HL by ten, leaving the quotient in HL and remainder in A. |
| [$4012](calls/40.md#s4012) | [00:01AF](rom.md#p0001AF) | `_DivHLByA` | Return | Divide HL by A. See the divisor limit before using large divisors. |
| [$4015](calls/40.md#s4015) | [00:02B3](rom.md#p0002B3) | `KbdScan` | Return | Scan the keyboard and update the key debounce state. |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | `_GetCSC` | Return | Read and clear the pending keyboard scan code. |
| [$401B](calls/40.md#s401B) | [00:03C5](rom.md#p0003C5) | `coorMon` | [Monitor](live.md#monitor) | Prepare the monitor for keyboard input. |
| [$401E](calls/40.md#s401E) | [00:03CF](rom.md#p0003CF) | `Mon` | [Monitor](live.md#monitor) | Enter the OS monitor’s key-processing loop. |
| [$4021](calls/40.md#s4021) | [00:0412](rom.md#p000412) | `MonForceKey` | [Monitor](live.md#monitor) | Enter the monitor with a key already supplied. |
| [$4024](calls/40.md#s4024) | [00:051A](rom.md#p00051A) | `SendKPress` | [Monitor](live.md#monitor) | Send a key to the current context’s main routine. |
| [$4027](calls/40.md#s4027) | [00:05F7](rom.md#p0005F7) | `_JForceCmdNoChar` | [Monitor](live.md#monitor) | Switch to the command screen without forwarding a character. |
| [$402A](calls/40.md#s402A) | [00:05F8](rom.md#p0005F8) | `JForceCmd` | [Monitor](live.md#monitor) | Switch to the command screen and forward the supplied key. |
| [$402D](calls/40.md#s402D) | [00:061D](rom.md#p00061D) | `sysErrHandler` | [Monitor](live.md#monitor) | Recover from a system error by reentering the monitor on its saved stack. |
| [$4030](calls/40.md#s4030) | [00:062A](rom.md#p00062A) | `NewContext` | Return | Change the active screen context and clear the pending key. |
| [$4033](calls/40.md#s4033) | [00:063B](rom.md#p00063B) | `NewContext0` | Return | Change context while retaining the pending key in the tested path. |
| [$4036](calls/40.md#s4036) | [00:0742](rom.md#p000742) | `PPutAwayPrompt` | Return | Run the prompt and context cleanup callbacks. |
| [$4039](calls/40.md#s4039) | [00:074D](rom.md#p00074D) | `PPutAway` | Return | Check whether to put away the current prompt. |
| [$403C](calls/40.md#s403C) | [00:075B](rom.md#p00075B) | `_PutAway` | Return | Request cleanup of the current context. |
| [$403F](calls/40.md#s403F) | [00:0773](rom.md#p000773) | `SizeWind` | Return | Call the current context’s window-sizing routine. |
| [$4042](calls/40.md#s4042) | [00:0784](rom.md#p000784) | `ErrorEP` | Return | Call the active context’s error routine. |
| [$4045](calls/40.md#s4045) | [00:0798](rom.md#p000798) | `callMain` | Return | Call the active context’s main routine. |
| [$4048](calls/40.md#s4048) | [00:07B5](rom.md#p0007B5) | `monErrHand` | [Monitor](live.md#monitor) | Set up the monitor’s error handler and resume monitor processing. |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | `_AppInit` | Return | Install the application’s context callbacks from the table at HL. |
| [$404E](calls/40.md#s404E) | [00:09C5](rom.md#p0009C5) | `Initialize` | [Monitor](live.md#monitor) | Initialize system RAM. This overwrites the calling program in the tested RAM range. |
| [$4051](calls/40.md#s4051) | [00:0AA9](rom.md#p000AA9) | `_LCD_BUSY` | Return | Wait for the LCD controller to become ready. |
| [$4054](calls/40.md#s4054) | [00:0BD5](rom.md#p000BD5) | `_Min` | Return | Return the smaller of OP1 and OP2 in OP1. |
| [$4057](calls/40.md#s4057) | [00:0BDE](rom.md#p000BDE) | `_Max` | Return | Return the larger of OP1 and OP2 in OP1. |
| [$405A](calls/40.md#s405A) | [00:0BEC](rom.md#p000BEC) | `_AbsO1PAbsO2` | Return | Add the absolute values of OP1 and OP2. |
| [$405D](calls/40.md#s405D) | [00:0BF4](rom.md#p000BF4) | `_Intgr` | Return | Round OP1 down to the greatest integer no larger than the input. |
| [$4060](calls/40.md#s4060) | [00:0C0A](rom.md#p000C0A) | `_Trunc` | Return | Discard the fractional part of OP1, rounding toward zero. |
| [$4063](calls/40.md#s4063) | [00:0C0E](rom.md#p000C0E) | `_InvSub` | Return | Subtract OP1 from OP2 and put the difference in OP1. |
| [$4066](calls/40.md#s4066) | [00:0C13](rom.md#p000C13) | `_Times2` | Return | Double OP1. |
| [$4069](calls/40.md#s4069) | [00:0C16](rom.md#p000C16) | `_Plus1` | Return | Add one to OP1. |
| [$406C](calls/40.md#s406C) | [00:0C25](rom.md#p000C25) | `_Minus1` | Return | Subtract one from OP1. |
| [$406F](calls/40.md#s406F) | [00:0C28](rom.md#p000C28) | `_FPSub` | Return | Subtract OP2 from OP1. |
| [$4072](calls/40.md#s4072) | [00:0C2F](rom.md#p000C2F) | `_FPAdd` | Return | Add OP2 to OP1. |
| [$4075](calls/40.md#s4075) | [00:0CFC](rom.md#p000CFC) | `_DToR` | Return | Convert OP1 from degrees to radians. |
| [$4078](calls/40.md#s4078) | [00:0D05](rom.md#p000D05) | `_RToD` | Return | Convert OP1 from radians to degrees. |
| [$407B](calls/40.md#s407B) | [00:0D0E](rom.md#p000D0E) | `_Cube` | Return | Cube OP1. |
| [$407E](calls/40.md#s407E) | [00:0D13](rom.md#p000D13) | `_TimesPt5` | Return | Halve OP1. |
| [$4081](calls/40.md#s4081) | [00:0D1B](rom.md#p000D1B) | `_FPSquare` | Return | Square OP1. |
| [$4084](calls/40.md#s4084) | [00:0D1C](rom.md#p000D1C) | `_FPMult` | Return | Multiply OP1 by OP2. |
| [$4087](calls/40.md#s4087) | [00:0E04](rom.md#p000E04) | `LJRND` | Return | Left-justify the decimal mantissa of OP1 before rounding. |
| [$408A](calls/40.md#s408A) | [00:0E46](rom.md#p000E46) | `_InvOP1SC` | Return | Negate both components in OP1 and OP2. |
| [$408D](calls/40.md#s408D) | [00:0E49](rom.md#p000E49) | `_InvOP1S` | Return | Negate the real number in OP1. |
| [$4090](calls/40.md#s4090) | [00:0E59](rom.md#p000E59) | `_InvOP2S` | Return | Negate the real number in OP2. |
| [$4093](calls/40.md#s4093) | [00:0E6F](rom.md#p000E6F) | `_Frac` | Return | Keep the signed fractional part of OP1. |
| [$4096](calls/40.md#s4096) | [00:0EC9](rom.md#p000EC9) | `_FPRecip` | Return | Replace OP1 with its reciprocal. |
| [$4099](calls/40.md#s4099) | [00:0ECD](rom.md#p000ECD) | `_FPDiv` | Return | Divide OP1 by OP2. |
| [$409C](calls/40.md#s409C) | [02:6CD3](rom.md#p026CD3) | `_SqRoot` | Return | Take the square root of OP1. |
| [$409F](calls/40.md#s409F) | [02:6561](rom.md#p026561) | `_RndGuard` | Return | Round OP1 using its guard digits. |
| [$40A2](calls/40.md#s40A2) | [02:657B](rom.md#p02657B) | `_RnFx` | Return | Round OP1 according to the fixed-decimal setting. |
| [$40A5](calls/40.md#s40A5) | [00:0FAD](rom.md#p000FAD) | `_Int` | Return | Take the integer part of OP1 toward zero. |
| [$40A8](calls/40.md#s40A8) | [00:0FAF](rom.md#p000FAF) | `_Round` | Return | Round OP1 to the number of decimal places in D. |
| [$40AB](calls/40.md#s40AB) | [02:6D98](rom.md#p026D98) | `_LnX` | Return | Take the natural logarithm of OP1. |
| [$40AE](calls/40.md#s40AE) | [02:6DB1](rom.md#p026DB1) | `_LogX` | Return | Take the base-ten logarithm of OP1. |
| [$40B1](calls/40.md#s40B1) | [00:0F96](rom.md#p000F96) | `LJNORND` | Return | Normalize the mantissa without rounding. |
| [$40B4](calls/40.md#s40B4) | [02:6EF7](rom.md#p026EF7) | `_EToX` | Return | Raise e to the power in OP1. |
| [$40B7](calls/40.md#s40B7) | [02:6F01](rom.md#p026F01) | `_TenX` | Return | Raise ten to the power in OP1. |
| [$40BA](calls/40.md#s40BA) | [02:71D9](rom.md#p0271D9) | `_SinCosRad` | Return | Compute sine and cosine together for an angle in radians. |
| [$40BD](calls/40.md#s40BD) | [02:71DD](rom.md#p0271DD) | `_Sin` | Return | Compute the sine of OP1. |
| [$40C0](calls/40.md#s40C0) | [02:71E1](rom.md#p0271E1) | `_Cos` | Return | Compute the cosine of OP1. |
| [$40C3](calls/40.md#s40C3) | [02:71E5](rom.md#p0271E5) | `_Tan` | Return | Compute the tangent of OP1. |
| [$40C6](calls/40.md#s40C6) | [02:74C1](rom.md#p0274C1) | `_SinHCosH` | Return | Compute hyperbolic sine and cosine together. |
| [$40C9](calls/40.md#s40C9) | [02:74C5](rom.md#p0274C5) | `_TanH` | Return | Compute the hyperbolic tangent of OP1. |
| [$40CC](calls/40.md#s40CC) | [02:74C9](rom.md#p0274C9) | `_CosH` | Return | Compute the hyperbolic cosine of OP1. |
| [$40CF](calls/40.md#s40CF) | [02:74CD](rom.md#p0274CD) | `_SinH` | Return | Compute the hyperbolic sine of OP1. |
| [$40D2](calls/40.md#s40D2) | [02:7564](rom.md#p027564) | `_ACosRad` | Return | Return the inverse cosine in radians. |
| [$40D5](calls/40.md#s40D5) | [02:756A](rom.md#p02756A) | `_ATanRad` | Return | Return the inverse tangent in radians. |
| [$40D8](calls/40.md#s40D8) | [02:756F](rom.md#p02756F) | `_ATan2Rad` | Return | **Caller dependency missing from the SDK input list.** Set D=0 for the tested atan2(OP1, OP2) convention. The shared path at 02:75E6 adjusts D for operand signs, then carries its initial bits into the mode byte via the stack. With identical positive operands 1 and 2, changing D alone from $00 to $80 changes the radian result from about 0.463648 to 0.549306. The latter agrees with atanh(1/2) for this case. $40D8 forces radians while $40E7 observes trigDeg. |
| [$40DB](calls/40.md#s40DB) | [02:7575](rom.md#p027575) | `_ASinRad` | Return | Return the inverse sine in radians. |
| [$40DE](calls/40.md#s40DE) | [02:757A](rom.md#p02757A) | `_ACos` | Return | Compute inverse cosine in the current angle mode. |
| [$40E1](calls/40.md#s40E1) | [02:7584](rom.md#p027584) | `_ATan` | Return | Compute inverse tangent in the current angle mode. |
| [$40E4](calls/40.md#s40E4) | [02:758C](rom.md#p02758C) | `_ASin` | Return | Compute inverse sine in the current angle mode. |
| [$40E7](calls/40.md#s40E7) | [02:75E4](rom.md#p0275E4) | `_ATan2` | Return | **Caller dependency missing from the SDK input list.** Set D=0 for the tested atan2(OP1, OP2) convention. The shared path at 02:75E6 adjusts D for operand signs, then carries its initial bits into the mode byte via the stack. With identical positive operands 1 and 2, changing D alone from $00 to $80 changes the radian result from about 0.463648 to 0.549306. The latter agrees with atanh(1/2) for this case. $40D8 forces radians while $40E7 observes trigDeg. |
| [$40EA](calls/40.md#s40EA) | [02:77A4](rom.md#p0277A4) | `_ATanH` | Return | Compute inverse hyperbolic tangent. |
| [$40ED](calls/40.md#s40ED) | [02:77F1](rom.md#p0277F1) | `_ASinH` | Return | Compute inverse hyperbolic sine. |
| [$40F0](calls/40.md#s40F0) | [02:77FF](rom.md#p0277FF) | `_ACosH` | Return | Compute inverse hyperbolic cosine. |
| [$40F3](calls/40.md#s40F3) | [02:4F82](rom.md#p024F82) | `_PToR` | Return | Convert radius and angle to Cartesian coordinates. |
| [$40F6](calls/40.md#s40F6) | [02:4FA0](rom.md#p024FA0) | `_RToP` | Return | Convert Cartesian coordinates to radius and angle. |
| [$40F9](calls/40.md#s40F9) | [00:1091](rom.md#p001091) | `_HLTimes9` | Return | Multiply HL by nine to convert an entry count to a byte count. |
| [$40FC](calls/40.md#s40FC) | [00:109B](rom.md#p00109B) | `_CkOP1Cplx` | Return | Test whether OP1 has the complex type tag. |
| [$40FF](calls/40.md#s40FF) | [00:10A3](rom.md#p0010A3) | `_CkOP1Real` | Return | Test whether OP1 has the Real type tag. |

<a id="q41"></a>
## $41xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4102](calls/41.md#s4102) | [02:6542](rom.md#p026542) | `_Angle` | Return | Find the angle of the point with coordinates OP1 and OP2. |
| [$4105](calls/41.md#s4105) | [00:10B4](rom.md#p0010B4) | `_COP1Set0` | Return | Set both components of the complex operand to zero. |
| [$4108](calls/41.md#s4108) | [00:10D7](rom.md#p0010D7) | `_CpOP4OP3` | Return | Compare OP4 against OP3. |
| [$410B](calls/41.md#s410B) | [00:10DF](rom.md#p0010DF) | `_Mov9OP2Cp` | Return | Load a nine-byte number from HL and compare OP1 with it. |
| [$410E](calls/41.md#s410E) | [00:10E4](rom.md#p0010E4) | `_AbsO1O2Cp` | Return | Compare the magnitudes of OP1 and OP2. |
| [$4111](calls/41.md#s4111) | [00:10EA](rom.md#p0010EA) | `_CpOP1OP2` | Return | Compare OP1 against OP2. Carry indicates less than and Z indicates equality. |
| [$4114](calls/41.md#s4114) | [00:1140](rom.md#p001140) | `_OP3ToOP4` | Return | Copy all 11 bytes of OP3 into OP4, leaving OP3 intact. |
| [$4117](calls/41.md#s4117) | [00:1149](rom.md#p001149) | `_OP1ToOP4` | Return | Copy all 11 bytes of OP1 into OP4, leaving OP1 intact. |
| [$411A](calls/41.md#s411A) | [00:1152](rom.md#p001152) | `_OP2ToOP4` | Return | Copy all 11 bytes of OP2 into OP4, leaving OP2 intact. |
| [$411D](calls/41.md#s411D) | [00:115B](rom.md#p00115B) | `_OP4ToOP2` | Return | Copy all 11 bytes of OP4 into OP2, leaving OP4 intact. |
| [$4120](calls/41.md#s4120) | [00:1164](rom.md#p001164) | `_OP3ToOP2` | Return | Copy all 11 bytes of OP3 into OP2, leaving OP3 intact. |
| [$4123](calls/41.md#s4123) | [00:116C](rom.md#p00116C) | `_OP1ToOP3` | Return | Copy all 11 bytes of OP1 into OP3, leaving OP1 intact. |
| [$4126](calls/41.md#s4126) | [00:1174](rom.md#p001174) | `_OP5ToOP2` | Return | Copy all 11 bytes of OP5 into OP2, leaving OP5 intact. |
| [$4129](calls/41.md#s4129) | [00:117C](rom.md#p00117C) | `_OP5ToOP6` | Return | Copy all 11 bytes of OP5 into OP6, leaving OP5 intact. |
| [$412C](calls/41.md#s412C) | [00:1184](rom.md#p001184) | `_OP5ToOP4` | Return | Copy all 11 bytes of OP5 into OP4, leaving OP5 intact. |
| [$412F](calls/41.md#s412F) | [00:118C](rom.md#p00118C) | `_OP1ToOP2` | Return | Copy all 11 bytes of OP1 into OP2, leaving OP1 intact. |
| [$4132](calls/41.md#s4132) | [00:1194](rom.md#p001194) | `_OP6ToOP2` | Return | Copy all 11 bytes of OP6 into OP2, leaving OP6 intact. |
| [$4135](calls/41.md#s4135) | [00:119C](rom.md#p00119C) | `_OP6ToOP1` | Return | Copy all 11 bytes of OP6 into OP1, leaving OP6 intact. |
| [$4138](calls/41.md#s4138) | [00:11A1](rom.md#p0011A1) | `_OP4ToOP1` | Return | Copy all 11 bytes of OP4 into OP1, leaving OP4 intact. |
| [$413B](calls/41.md#s413B) | [00:11A6](rom.md#p0011A6) | `_OP5ToOP1` | Return | Copy all 11 bytes of OP5 into OP1, leaving OP5 intact. |
| [$413E](calls/41.md#s413E) | [00:11AB](rom.md#p0011AB) | `_OP3ToOP1` | Return | Copy all 11 bytes of OP3 into OP1, leaving OP3 intact. |
| [$4141](calls/41.md#s4141) | [00:11B0](rom.md#p0011B0) | `_OP6ToOP5` | Return | Copy all 11 bytes of OP6 into OP5, leaving OP6 intact. |
| [$4144](calls/41.md#s4144) | [00:11B5](rom.md#p0011B5) | `_OP4ToOP5` | Return | Copy all 11 bytes of OP4 into OP5, leaving OP4 intact. |
| [$4147](calls/41.md#s4147) | [00:11BD](rom.md#p0011BD) | `_OP3ToOP5` | Return | Copy all 11 bytes of OP3 into OP5, leaving OP3 intact. |
| [$414A](calls/41.md#s414A) | [00:11C5](rom.md#p0011C5) | `_OP2ToOP5` | Return | Copy all 11 bytes of OP2 into OP5, leaving OP2 intact. |
| [$414D](calls/41.md#s414D) | [00:11CD](rom.md#p0011CD) | `_OP2ToOP6` | Return | Copy all 11 bytes of OP2 into OP6, leaving OP2 intact. |
| [$4150](calls/41.md#s4150) | [00:11D5](rom.md#p0011D5) | `_OP1ToOP6` | Return | Copy all 11 bytes of OP1 into OP6, leaving OP1 intact. |
| [$4153](calls/41.md#s4153) | [00:11DD](rom.md#p0011DD) | `_OP1ToOP5` | Return | Copy all 11 bytes of OP1 into OP5, leaving OP1 intact. |
| [$4156](calls/41.md#s4156) | [00:11E5](rom.md#p0011E5) | `_OP2ToOP1` | Return | Copy all 11 bytes of OP2 into OP1, leaving OP2 intact. |
| [$4159](calls/41.md#s4159) | [00:11EB](rom.md#p0011EB) | `Mov11B` | Return | Copy 11 consecutive bytes from the address in HL to the address in DE. |
| [$415C](calls/41.md#s415C) | [00:11ED](rom.md#p0011ED) | `_Mov10B` | Return | Copy 10 consecutive bytes from the address in HL to the address in DE. |
| [$415F](calls/41.md#s415F) | [00:11EF](rom.md#p0011EF) | `_Mov9B` | Return | Copy 9 consecutive bytes from the address in HL to the address in DE. |
| [$4162](calls/41.md#s4162) | [00:11EF](rom.md#p0011EF) | `_mov9B2` | Return | Copy 9 consecutive bytes from the address in HL to the address in DE. |
| [$4165](calls/41.md#s4165) | [00:11F1](rom.md#p0011F1) | `_Mov8B` | Return | Copy 8 consecutive bytes from the address in HL to the address in DE. |
| [$4168](calls/41.md#s4168) | [00:11F3](rom.md#p0011F3) | `_Mov7B` | Return | Copy 7 consecutive bytes from the address in HL to the address in DE. |
| [$416B](calls/41.md#s416B) | [00:11F3](rom.md#p0011F3) | `_Mov7B2` | Return | Copy 7 consecutive bytes from the address in HL to the address in DE. |
| [$416E](calls/41.md#s416E) | [00:1244](rom.md#p001244) | `_OP2ToOP3` | Return | Copy all 11 bytes of OP2 into OP3, leaving OP2 intact. |
| [$4171](calls/41.md#s4171) | [00:124C](rom.md#p00124C) | `_OP4ToOP3` | Return | Copy all 11 bytes of OP4 into OP3, leaving OP4 intact. |
| [$4174](calls/41.md#s4174) | [00:1251](rom.md#p001251) | `_OP5ToOP3` | Return | Copy all 11 bytes of OP5 into OP3, leaving OP5 intact. |
| [$4177](calls/41.md#s4177) | [00:1256](rom.md#p001256) | `_OP4ToOP6` | Return | Copy all 11 bytes of OP4 into OP6, leaving OP4 intact. |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | `_Mov9ToOP1` | Return | Copy a nine-byte number from HL to OP1. |
| [$417D](calls/41.md#s417D) | [00:1263](rom.md#p001263) | `_Mov9OP1OP2` | Return | Load adjacent nine-byte numbers into OP1 and OP2. |
| [$4180](calls/41.md#s4180) | [00:1264](rom.md#p001264) | `_Mov9ToOP2` | Return | Copy a nine-byte number from HL to OP2. |
| [$4183](calls/41.md#s4183) | [00:1269](rom.md#p001269) | `_MovFrOP1` | Return | Copy the nine-byte value in OP1 to the address in DE. |
| [$4186](calls/41.md#s4186) | [00:126E](rom.md#p00126E) | `_OP4Set1` | Return | Put the number 1 in OP4 in TI floating-point format. |
| [$4189](calls/41.md#s4189) | [00:1273](rom.md#p001273) | `_OP3Set1` | Return | Put the number 1 in OP3 in TI floating-point format. |
| [$418C](calls/41.md#s418C) | [00:1278](rom.md#p001278) | `_OP2Set8` | Return | Put the number 8 in OP2 in TI floating-point format. |
| [$418F](calls/41.md#s418F) | [00:127F](rom.md#p00127F) | `_OP2Set5` | Return | Put the number 5 in OP2 in TI floating-point format. |
| [$4192](calls/41.md#s4192) | [00:1281](rom.md#p001281) | `_OP2SetA` | Return | Convert the two packed decimal digits in A to a real in OP2. For example, $45 gives 4.5. |
| [$4195](calls/41.md#s4195) | [00:1286](rom.md#p001286) | `_OP2Set4` | Return | Put the number 4 in OP2 in TI floating-point format. |
| [$4198](calls/41.md#s4198) | [00:128D](rom.md#p00128D) | `_OP2Set3` | Return | Put the number 3 in OP2 in TI floating-point format. |
| [$419B](calls/41.md#s419B) | [00:1295](rom.md#p001295) | `_OP1Set1` | Return | Put the number 1 in OP1 in TI floating-point format. |
| [$419E](calls/41.md#s419E) | [00:129A](rom.md#p00129A) | `_OP1Set4` | Return | Put the number 4 in OP1 in TI floating-point format. |
| [$41A1](calls/41.md#s41A1) | [00:12A1](rom.md#p0012A1) | `_OP1Set3` | Return | Put the number 3 in OP1 in TI floating-point format. |
| [$41A4](calls/41.md#s41A4) | [00:12A8](rom.md#p0012A8) | `_OP3Set2` | Return | Put the number 2 in OP3 in TI floating-point format. |
| [$41A7](calls/41.md#s41A7) | [00:12AD](rom.md#p0012AD) | `_OP1Set2` | Return | Put the number 2 in OP1 in TI floating-point format. |
| [$41AA](calls/41.md#s41AA) | [00:12B2](rom.md#p0012B2) | `_OP2Set2` | Return | Put the number 2 in OP2 in TI floating-point format. |
| [$41AD](calls/41.md#s41AD) | [00:12BD](rom.md#p0012BD) | `_OP2Set1` | Return | Put the number 1 in OP2 in TI floating-point format. |
| [$41B0](calls/41.md#s41B0) | [00:12CC](rom.md#p0012CC) | `_Zero16D` | Return | Clear eight bytes at HL, enough for sixteen packed decimal digits. |
| [$41B3](calls/41.md#s41B3) | [00:12DD](rom.md#p0012DD) | `_OP5Set0` | Return | Put the number 0 in OP5 in TI floating-point format. |
| [$41B6](calls/41.md#s41B6) | [00:12E2](rom.md#p0012E2) | `_OP4Set0` | Return | Put the number 0 in OP4 in TI floating-point format. |
| [$41B9](calls/41.md#s41B9) | [00:12E7](rom.md#p0012E7) | `_OP3Set0` | Return | Put the number 0 in OP3 in TI floating-point format. |
| [$41BC](calls/41.md#s41BC) | [00:12F3](rom.md#p0012F3) | `_OP2Set0` | Return | Put the number 0 in OP2 in TI floating-point format. |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | `_OP1Set0` | Return | Put the number 0 in OP1 in TI floating-point format. |
| [$41C2](calls/41.md#s41C2) | [00:12F9](rom.md#p0012F9) | `SetNum0` | Return | Write floating-point zero at HL. |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | `_ZeroOP1` | Return | Clear all 11 bytes of OP1, including the two bytes beyond a stored real. |
| [$41C8](calls/41.md#s41C8) | [00:1306](rom.md#p001306) | `_ZeroOP2` | Return | Clear all 11 bytes of OP2, including the two bytes beyond a stored real. |
| [$41CB](calls/41.md#s41CB) | [00:130B](rom.md#p00130B) | `_ZeroOP3` | Return | Clear all 11 bytes of OP3, including the two bytes beyond a stored real. |
| [$41CE](calls/41.md#s41CE) | [00:130E](rom.md#p00130E) | `_ZeroOP` | Return | Clear an eleven-byte operand register at HL. |
| [$41D1](calls/41.md#s41D1) | [00:1316](rom.md#p001316) | `_ClrLp` | Return | Clear a counted block of bytes at HL. |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | `_ShRAcc` | Return | Move the high four bits of A into its low half. |
| [$41D7](calls/41.md#s41D7) | [00:1325](rom.md#p001325) | `ShLAcc` | Return | Shift the low four bits of A into its high half. |
| [$41DA](calls/41.md#s41DA) | [00:1333](rom.md#p001333) | `_ShR18` | Return | Shift an 18-digit packed decimal field right by one digit. |
| [$41DD](calls/41.md#s41DD) | [00:1334](rom.md#p001334) | `_SHR18A` | Return | Shift an 18-digit packed decimal field right using A for the incoming digit. |
| [$41E0](calls/41.md#s41E0) | [00:133C](rom.md#p00133C) | `_SHR16` | Return | Shift a 16-digit mantissa right one decimal place. |
| [$41E3](calls/41.md#s41E3) | [00:1340](rom.md#p001340) | `_SHR14` | Return | Shift a 14-digit mantissa right one decimal place. |
| [$41E6](calls/41.md#s41E6) | [00:1370](rom.md#p001370) | `_SHL16` | Return | Shift a 16-digit mantissa left one decimal place. |
| [$41E9](calls/41.md#s41E9) | [00:1374](rom.md#p001374) | `_SHL14` | Return | Shift a 14-digit mantissa left one decimal place. |
| [$41EC](calls/41.md#s41EC) | [00:1394](rom.md#p001394) | `_SRDO1` | Return | Shift OP1’s decimal digits right. |
| [$41EF](calls/41.md#s41EF) | [00:13A1](rom.md#p0013A1) | `_SHRDRND` | Return | Shift the decimal mantissa right on the rounding path. |
| [$41F2](calls/41.md#s41F2) | [00:13E1](rom.md#p0013E1) | `_MANTPA` | Return | Carry a decimal increment through the mantissa. |
| [$41F5](calls/41.md#s41F5) | [00:13E3](rom.md#p0013E3) | `_ADDPROP` | Return | Propagate carry across packed decimal digits. |
| [$41F8](calls/41.md#s41F8) | [00:13E4](rom.md#p0013E4) | `_ADDPROPLP` | Return | Continue propagating a decimal carry through more digits. |
| [$41FB](calls/41.md#s41FB) | [00:1427](rom.md#p001427) | `_ADD16D` | Return | Add two 16-digit packed decimal values. |
| [$41FE](calls/41.md#s41FE) | [00:142D](rom.md#p00142D) | `_ADD14D` | Return | Add two 14-digit packed decimal values. |

<a id="q42"></a>
## $42xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4201](calls/42.md#s4201) | [00:149C](rom.md#p00149C) | `_SUB16D` | Return | Subtract 16-digit packed decimal values. |
| [$4204](calls/42.md#s4204) | [00:14A2](rom.md#p0014A2) | `_SUB14D` | Return | Subtract 14-digit packed decimal values. |
| [$4207](calls/42.md#s4207) | [00:14E5](rom.md#p0014E5) | `_OP2ExOP6` | Return | Exchange the full 11-byte contents of OP2 and OP6. |
| [$420A](calls/42.md#s420A) | [00:14EA](rom.md#p0014EA) | `_OP5ExOP6` | Return | Exchange the full 11-byte contents of OP5 and OP6. |
| [$420D](calls/42.md#s420D) | [00:14F2](rom.md#p0014F2) | `_OP1ExOP5` | Return | Exchange the full 11-byte contents of OP1 and OP5. |
| [$4210](calls/42.md#s4210) | [00:14F7](rom.md#p0014F7) | `_OP1ExOP6` | Return | Exchange the full 11-byte contents of OP1 and OP6. |
| [$4213](calls/42.md#s4213) | [00:14FC](rom.md#p0014FC) | `_OP2ExOP4` | Return | Exchange the full 11-byte contents of OP2 and OP4. |
| [$4216](calls/42.md#s4216) | [00:1501](rom.md#p001501) | `_OP2ExOP5` | Return | Exchange the full 11-byte contents of OP2 and OP5. |
| [$4219](calls/42.md#s4219) | [00:1509](rom.md#p001509) | `_OP1ExOP3` | Return | Exchange the full 11-byte contents of OP1 and OP3. |
| [$421C](calls/42.md#s421C) | [00:150E](rom.md#p00150E) | `_OP1ExOP4` | Return | Exchange the full 11-byte contents of OP1 and OP4. |
| [$421F](calls/42.md#s421F) | [00:151C](rom.md#p00151C) | `_OP1ExOP2` | Return | Exchange the full 11-byte contents of OP1 and OP2. |
| [$4222](calls/42.md#s4222) | [00:1524](rom.md#p001524) | `_ExLp` | Return | Exchange the two counted memory ranges addressed by HL and DE. |
| [$4225](calls/42.md#s4225) | [00:152E](rom.md#p00152E) | `_CkOP1C0` | Return | Test whether both components of a complex number are zero. |
| [$4228](calls/42.md#s4228) | [00:1533](rom.md#p001533) | `_CkOP1FP0` | Return | Test OP1 for floating-point zero using its first mantissa byte. |
| [$422B](calls/42.md#s422B) | [00:1538](rom.md#p001538) | `_CkOP2FP0` | Return | Test OP2 for floating-point zero using its first mantissa byte. |
| [$422E](calls/42.md#s422E) | [00:1541](rom.md#p001541) | `_PosNo0Int` | Return | Test OP1 for a strictly positive integer. |
| [$4231](calls/42.md#s4231) | [00:1547](rom.md#p001547) | `_CkPosInt` | Return | Test OP1 for a nonnegative integer. |
| [$4234](calls/42.md#s4234) | [00:1550](rom.md#p001550) | `_CkInt` | Return | Check whether OP1 is an integer. |
| [$4237](calls/42.md#s4237) | [00:1554](rom.md#p001554) | `_CkOdd` | Return | Check the parity of the integer in OP1. |
| [$423A](calls/42.md#s423A) | [00:1589](rom.md#p001589) | `_CKOP1M` | Return | Compare the beginning of OP1’s mantissa with A and check the following digits. |
| [$423D](calls/42.md#s423D) | [00:1598](rom.md#p001598) | `GETCONOP1` | Return | Load a numeric constant selected by A into OP1. |
| [$4240](calls/42.md#s4240) | [00:159D](rom.md#p00159D) | `GETCONOP2` | Return | Load a numeric constant selected by A into OP2. |
| [$4243](calls/42.md#s4243) | [00:15B9](rom.md#p0015B9) | `_PIDIV2` | Data | **Data, not a routine.** Index 1 of the $15B0 table. Exponent $80 and packed digits 1570796326794897 encode π/2. Read via $423D or $4240 with A=1. |
| [$4246](calls/42.md#s4246) | [00:15C2](rom.md#p0015C2) | `_PIDIV4` | Data | **Data, not a routine.** Index 2 of the $15B0 table. Exponent $7F and digits 7853981633974483 encode π/4. Read via $423D or $4240 with A=2. |
| [$4249](calls/42.md#s4249) | [00:15EF](rom.md#p0015EF) | `TwoPiDigits` | Data | **Data, not a routine.** Seven packed BCD bytes at $15EF hold 62831853071796, the significand of 2π. At 02:720D the code loads this address into HL and calls $123F to copy seven bytes to OP3+2. Another reader at 1A:6BD2 uses the seven-byte copy tail directly. The exponent is external. |
| [$424C](calls/42.md#s424C) | [00:15F6](rom.md#p0015F6) | `PiDigits` | Data | **Data candidate.** The seven bytes at $15F6 read 31415926535898 in packed decimal. They follow the 2π significand and precede the π/4 and π/2 digit sequences. No aligned exponent byte is included. Treating these bytes as instructions would load SP with $5941. A consumer of this exact pointer remains to be confirmed. |
| [$424F](calls/42.md#s424F) | [00:160B](rom.md#p00160B) | `_ExpToHex` | Return | Convert the biased decimal exponent at HL to an integer. |
| [$4252](calls/42.md#s4252) | [00:1615](rom.md#p001615) | `_OP1ExpToDec` | Return | Convert OP1’s biased exponent for decimal display. |
| [$4255](calls/42.md#s4255) | [00:1632](rom.md#p001632) | `_CkOP2Pos` | Return | Test whether OP2’s sign bit is clear. |
| [$4258](calls/42.md#s4258) | [00:1637](rom.md#p001637) | `_CkOP1Pos` | Return | Test whether OP1’s sign bit is clear. |
| [$425B](calls/42.md#s425B) | [00:163D](rom.md#p00163D) | `_ClrOP2S` | Return | Clear OP2’s sign bit. |
| [$425E](calls/42.md#s425E) | [00:1642](rom.md#p001642) | `_ClrOP1S` | Return | Take the absolute value of OP1 by clearing its sign bit. |
| [$4261](calls/42.md#s4261) | [00:1649](rom.md#p001649) | `FDiv100` | Return | Divide OP1 by 100. |
| [$4264](calls/42.md#s4264) | [00:164C](rom.md#p00164C) | `FDiv10` | Return | Divide OP1 by ten. |
| [$4267](calls/42.md#s4267) | [00:1657](rom.md#p001657) | `_DecO1Exp` | Return | Lower OP1’s decimal exponent by one. |
| [$426A](calls/42.md#s426A) | [00:165F](rom.md#p00165F) | `IncO1Exp` | Return | Raise OP1’s decimal exponent by one. |
| [$426D](calls/42.md#s426D) | [00:1662](rom.md#p001662) | `_INCEXP` | Return | Increment the exponent byte at HL. |
| [$4270](calls/42.md#s4270) | [00:1667](rom.md#p001667) | `_CkValidNum` | Return | Check the numeric operand before using it. |
| [$4273](calls/42.md#s4273) | [00:16A7](rom.md#p0016A7) | `_GETEXP` | Return | Compare OP1’s exponent with the encoding for a power of zero. |
| [$4276](calls/42.md#s4276) | [00:16B3](rom.md#p0016B3) | `_HTimesL` | Return | Multiply the unsigned bytes H and L into HL. |
| [$4279](calls/42.md#s4279) | [00:16BF](rom.md#p0016BF) | `_EOP1NotReal` | Return | Require a real operand in OP1. |
| [$427C](calls/42.md#s427C) | [00:16F5](rom.md#p0016F5) | `_ThetaName` | Return | Put the variable name θ into OP1. |
| [$427F](calls/42.md#s427F) | [00:16F9](rom.md#p0016F9) | `_RName` | Return | Put the variable name R into OP1. |
| [$4282](calls/42.md#s4282) | [00:16FD](rom.md#p0016FD) | `RegEqName` | Return | Build the RegEQ name in OP1. |
| [$4285](calls/42.md#s4285) | [00:1703](rom.md#p001703) | `nName` | Return | Build the name for n in OP1. |
| [$4288](calls/42.md#s4288) | [00:170E](rom.md#p00170E) | `_XName` | Return | Put the variable name X into OP1. |
| [$428B](calls/42.md#s428B) | [00:1712](rom.md#p001712) | `_YName` | Return | Put the variable name Y into OP1. |
| [$428E](calls/42.md#s428E) | [00:1716](rom.md#p001716) | `_TName` | Return | Put the variable name T into OP1. |
| [$4291](calls/42.md#s4291) | [00:1718](rom.md#p001718) | `RealName` | Return | Build a real-variable name in OP1. |
| [$4294](calls/42.md#s4294) | [00:1721](rom.md#p001721) | `_SETesTOfps` | Return | Record the current Floating Point Stack pointer as the expression stack boundary. |
| [$4297](calls/42.md#s4297) | [00:1728](rom.md#p001728) | `MarkTempDirty` | Return | Mark a temporary object in the symbol table for cleanup. |
| [$429A](calls/42.md#s429A) | [00:176C](rom.md#p00176C) | `_OP1MOP2EXP` | Return | Subtract the exponent of OP2 from that of OP1. |
| [$429D](calls/42.md#s429D) | [00:1776](rom.md#p001776) | `_OP1EXPMinusE` | Return | Subtract E from OP1’s exponent. |
| [$42A0](calls/42.md#s42A0) | [00:178A](rom.md#p00178A) | `_CHKERRBREAK` | Return | Check whether the user requested a break. |
| [$42A3](calls/42.md#s42A3) | [00:179C](rom.md#p00179C) | `_IsA2ByteTok` | Return | Check whether A starts a two-byte calculator token. |
| [$42A6](calls/42.md#s42A6) | [00:17B4](rom.md#p0017B4) | `_GETLASTENTRY` | Return | Select an expression from the home screen’s entry history. |
| [$42A9](calls/42.md#s42A9) | [00:17CF](rom.md#p0017CF) | `_GETLASTENTRYPTR` | Return | Locate a numbered history entry by walking its length-prefixed records. |
| [$42AC](calls/42.md#s42AC) | [00:17E5](rom.md#p0017E5) | `_REGCLRCHNG` | Return | Clear the recorded change flags. |
| [$42AF](calls/42.md#s42AF) | [00:1866](rom.md#p001866) | `_RESETWINTOP` | Return | Reset the top row of the text window for the current display mode. |
| [$42B2](calls/42.md#s42B2) | [00:187F](rom.md#p00187F) | `LCDSetYAutoInc` | Return | Select automatic Y increment on the LCD controller. |
| [$42B5](calls/42.md#s42B5) | [00:1889](rom.md#p001889) | `LCDSetXAutoInc` | Return | Select automatic X increment on the LCD controller. |
| [$42B8](calls/42.md#s42B8) | [00:188E](rom.md#p00188E) | `_ISO1NONTLSTorPROG` | Return | Test OP1 for a named list or program. |
| [$42BB](calls/42.md#s42BB) | [00:1896](rom.md#p001896) | `_ISO1NONTEMPLST` | Return | Check the name prefix used for a nontemporary list. |
| [$42BE](calls/42.md#s42BE) | [00:189C](rom.md#p00189C) | `_IS_A_LSTorCLST` | Return | Test A for a real or complex list type. |
| [$42C1](calls/42.md#s42C1) | [00:18A2](rom.md#p0018A2) | `_CHK_HL_999` | Return | Check the 999-element limit and available memory. |
| [$42C4](calls/42.md#s42C4) | [00:18C3](rom.md#p0018C3) | `_Equ_or_NewEqu` | Return | Recognize the two equation object types. |
| [$42C7](calls/42.md#s42C7) | [00:18DF](rom.md#p0018DF) | `_ErrD_OP1NotPos` | Return | Check the sign of OP1 and signal a domain error for a rejected value. |
| [$42CA](calls/42.md#s42CA) | [00:18E6](rom.md#p0018E6) | `_ErrD_OP1Not_R` | Return | Require a real operand for a domain check. |
| [$42CD](calls/42.md#s42CD) | [00:18EB](rom.md#p0018EB) | `_ErrD_OP1NotPosInt` | Return | Require a positive integer for the operation. |
| [$42D0](calls/42.md#s42D0) | [00:18F0](rom.md#p0018F0) | `_ErrD_OP1_LE_0` | Return | Reject zero and negative values with a domain error. |
| [$42D3](calls/42.md#s42D3) | [00:18F3](rom.md#p0018F3) | `_ErrD_OP1_0` | Return | Reject zero with a domain error. |
| [$42D6](calls/42.md#s42D6) | [00:18F9](rom.md#p0018F9) | `_FINDSYM_GET_SIZE` | Return | Look up the named variable and determine its data size. |
| [$42D9](calls/42.md#s42D9) | [00:1903](rom.md#p001903) | `_STO_STATVAR` | Return | Store OP1 in the statistics result selected by A. |
| [$42DC](calls/42.md#s42DC) | [00:190F](rom.md#p00190F) | `_Rcl_StatVar` | Return | Recall the selected statistics result into OP1. |
| [$42DF](calls/42.md#s42DF) | [00:1914](rom.md#p001914) | `_CkOP2Real` | Return | Test the Real type tag in OP2. |
| [$42E2](calls/42.md#s42E2) | [00:1928](rom.md#p001928) | `_GET_X_INDIRECT` | Return | Use a list of indices to select an X value indirectly. |
| [$42E5](calls/42.md#s42E5) | [00:1A1C](rom.md#p001A1C) | `_MemChk` | Return | Calculate free RAM between the floating-point and operator stacks. |
| [$42E8](calls/42.md#s42E8) | [00:1A2E](rom.md#p001A2E) | `_CMPPRGNAMLEN1` | Return | Measure the length of a program name. |
| [$42EB](calls/42.md#s42EB) | [00:1A31](rom.md#p001A31) | `_CMPPRGNAMLEN` | Return | Count characters in a program name. |
| [$42EE](calls/42.md#s42EE) | [00:1A53](rom.md#p001A53) | `_FINDPROGSYM` | Return | Look up a program in the symbol table. |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | `_ChkFindSym` | Return | Look up the name in OP1 and signal a missing entry with carry. |
| [$42F4](calls/42.md#s42F4) | [00:1A5E](rom.md#p001A5E) | `_FindSym` | Return | Find the symbol table entry and data location of a named object. |
| [$42F7](calls/42.md#s42F7) | [00:1B7A](rom.md#p001B7A) | `_InsertMem` | Return | Make room in RAM by moving the data at and above DE and updating pointers. |
| [$42FA](calls/42.md#s42FA) | [00:1B84](rom.md#p001B84) | `InsertMemNoUpdateVAT` | Return | Open a gap in RAM without updating the symbol table. |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | `_EnoughMem` | Return | Check whether the requested RAM allocation fits. |

<a id="q43"></a>
## $43xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4300](calls/43.md#s4300) | [00:1BFC](rom.md#p001BFC) | `_CMPMEMNEED` | Return | Compare available RAM with the space required by the object. |
| [$4303](calls/43.md#s4303) | [00:1C06](rom.md#p001C06) | `_CREATEPVAR4` | Return | Allocate a program with a variable-length name. |
| [$4306](calls/43.md#s4306) | [00:1C33](rom.md#p001C33) | `_CREATEPVAR3` | Return | Complete program allocation using a name length on the caller’s stack. |
| [$4309](calls/43.md#s4309) | [00:1C6B](rom.md#p001C6B) | `_CREATEVAR3` | Return | Allocate data and a symbol table entry for a fixed-length name. |
| [$430C](calls/43.md#s430C) | [00:1C99](rom.md#p001C99) | `_CreateCplx` | Return | Create a complex variable. |
| [$430F](calls/43.md#s430F) | [00:1CA1](rom.md#p001CA1) | `_CreateReal` | Return | Create a real variable with nine bytes of data. |
| [$4312](calls/43.md#s4312) | [00:1CA8](rom.md#p001CA8) | `CreateTempRList` | Return | Allocate a temporary real list. |
| [$4315](calls/43.md#s4315) | [00:1CAE](rom.md#p001CAE) | `_CreateRList` | Return | Create a named real list. |
| [$4318](calls/43.md#s4318) | [00:1CD7](rom.md#p001CD7) | `CreateTempCList` | Return | Allocate a temporary complex list. |
| [$431B](calls/43.md#s431B) | [00:1CDD](rom.md#p001CDD) | `_CreateCList` | Return | Create a named complex list. |
| [$431E](calls/43.md#s431E) | [00:1CE3](rom.md#p001CE3) | `CreateTempRMat` | Return | Allocate a temporary real matrix. |
| [$4321](calls/43.md#s4321) | [00:1CE9](rom.md#p001CE9) | `_CreateRMat` | Return | Create a real matrix with the requested dimensions. |
| [$4324](calls/43.md#s4324) | [00:1CF1](rom.md#p001CF1) | `CreateTempString` | Return | Allocate a temporary string. |
| [$4327](calls/43.md#s4327) | [00:1CF7](rom.md#p001CF7) | `_CreateStrng` | Return | Create a named string. |
| [$432A](calls/43.md#s432A) | [00:1D05](rom.md#p001D05) | `_Create0Equ` | Return | Create an empty equation. |
| [$432D](calls/43.md#s432D) | [00:1D0A](rom.md#p001D0A) | `CreateTempEqu` | Return | Allocate a temporary equation. |
| [$4330](calls/43.md#s4330) | [00:1D10](rom.md#p001D10) | `_CreateEqu` | Return | Create a named equation. |
| [$4333](calls/43.md#s4333) | [00:1D14](rom.md#p001D14) | `_CreatePict` | Return | Create a picture variable. |
| [$4336](calls/43.md#s4336) | [00:1D1B](rom.md#p001D1B) | `CreateGDB` | Return | Create a graph database variable. |
| [$4339](calls/43.md#s4339) | [00:1D27](rom.md#p001D27) | `_CreateProg` | Return | Create a program. |
| [$433C](calls/43.md#s433C) | [00:1D5B](rom.md#p001D5B) | `_CHKDEL` | Return | Check an existing variable before replacing it. |
| [$433F](calls/43.md#s433F) | [00:1D64](rom.md#p001D64) | `_CHKDELA` | Return | Check whether the existing object’s storage can be reused. |
| [$4342](calls/43.md#s4342) | [00:1D9F](rom.md#p001D9F) | `_ADJPARSER` | Return | Relocate the three parser addresses after moving RAM. |
| [$4345](calls/43.md#s4345) | [00:1DC0](rom.md#p001DC0) | `AdjMath` | Return | Adjust the math workspace pointers affected by a memory move. |
| [$4348](calls/43.md#s4348) | [00:1E15](rom.md#p001E15) | `_ADJM7` | Return | Adjust the shorter group of workspace pointers. |
| [$434B](calls/43.md#s434B) | [00:1F46](rom.md#p001F46) | `_DELMEMA` | Return | Close a gap by shifting the following data toward lower addresses. |
| [$434E](calls/43.md#s434E) | [00:1F5C](rom.md#p001F5C) | `_GET_FORM_NUM` | Return | Read the name length from a symbol table entry. |
| [$4351](calls/43.md#s4351) | [00:1FC0](rom.md#p001FC0) | `_DelVar` | Return | Delete a variable and reclaim its storage. |
| [$4354](calls/43.md#s4354) | [00:1FC7](rom.md#p001FC7) | `_DELVARIO` | Return | Remove a variable on the link-transfer path. |
| [$4357](calls/43.md#s4357) | [00:2020](rom.md#p002020) | `_DelMem` | Return | Remove a range of RAM and move subsequent data down. |
| [$435A](calls/43.md#s435A) | [00:2023](rom.md#p002023) | `_DELVAR3D` | Return | Lower allocation boundaries and adjust affected pointers. |
| [$435D](calls/43.md#s435D) | [00:2028](rom.md#p002028) | `_DELVAR3C` | Return | Lower allocation boundaries without changing the tested data pointer. |
| [$4360](calls/43.md#s4360) | [00:2050](rom.md#p002050) | `DelVar3DC` | Return | Raise the allocation boundaries without moving the data in this path. |
| [$4363](calls/43.md#s4363) | [00:20A8](rom.md#p0020A8) | `IsFixedName` | Return | Check whether a variable uses a fixed-size name. |
| [$4366](calls/43.md#s4366) | [00:20CA](rom.md#p0020CA) | `DelVarEntry` | Return | Remove a symbol table entry and adjust affected pointers. |
| [$4369](calls/43.md#s4369) | [00:215A](rom.md#p00215A) | `_DataSizeA` | Return | Calculate an object’s data size using the size argument in BC. |
| [$436C](calls/43.md#s436C) | [00:2172](rom.md#p002172) | `_DataSize` | Return | Calculate an object’s data size using the object at HL. |
| [$436F](calls/43.md#s436F) | [00:21B1](rom.md#p0021B1) | `_PopMCplxO1` | Return | Pop a complex number into OP1 and OP2. |
| [$4372](calls/43.md#s4372) | [00:21B4](rom.md#p0021B4) | `_POPMCPLX` | Return | Pop a complex number into two operand slots starting at DE. |
| [$4375](calls/43.md#s4375) | [00:21B7](rom.md#p0021B7) | `_MOVCPLX` | Return | Copy a complex number into two operand slots starting at DE. |
| [$4378](calls/43.md#s4378) | [00:21BF](rom.md#p0021BF) | `_PopOP5` | Return | Take the top real value off the Floating Point Stack and put it in OP5. |
| [$437B](calls/43.md#s437B) | [00:21CF](rom.md#p0021CF) | `_PopOP3` | Return | Take the top real value off the Floating Point Stack and put it in OP3. |
| [$437E](calls/43.md#s437E) | [00:21DF](rom.md#p0021DF) | `_PopOP1` | Return | Take the top real value off the Floating Point Stack and put it in OP1. |
| [$4381](calls/43.md#s4381) | [00:21EB](rom.md#p0021EB) | `_PopRealO6` | Return | Take the top real value off the Floating Point Stack and put it in OP6. |
| [$4384](calls/43.md#s4384) | [00:21F0](rom.md#p0021F0) | `_PopRealO5` | Return | Take the top real value off the Floating Point Stack and put it in OP5. |
| [$4387](calls/43.md#s4387) | [00:21F5](rom.md#p0021F5) | `_PopRealO4` | Return | Take the top real value off the Floating Point Stack and put it in OP4. |
| [$438A](calls/43.md#s438A) | [00:21FA](rom.md#p0021FA) | `_PopRealO3` | Return | Take the top real value off the Floating Point Stack and put it in OP3. |
| [$438D](calls/43.md#s438D) | [00:21FF](rom.md#p0021FF) | `_PopRealO2` | Return | Take the top real value off the Floating Point Stack and put it in OP2. |
| [$4390](calls/43.md#s4390) | [00:2204](rom.md#p002204) | `_PopRealO1` | Return | Take the top real value off the Floating Point Stack and put it in OP1. |
| [$4393](calls/43.md#s4393) | [00:2207](rom.md#p002207) | `_PopReal` | Return | Pop nine bytes from the Floating Point Stack to DE. |
| [$4396](calls/43.md#s4396) | [00:220D](rom.md#p00220D) | `_FPOPCPLX` | Return | Discard the top two stack entries used for a complex number. |
| [$4399](calls/43.md#s4399) | [00:2210](rom.md#p002210) | `_FPOPREAL` | Return | Discard the top nine-byte stack entry. |
| [$439C](calls/43.md#s439C) | [00:2213](rom.md#p002213) | `_FPOPFPS` | Return | Lower the Floating Point Stack pointer by BC bytes. |
| [$439F](calls/43.md#s439F) | [00:221B](rom.md#p00221B) | `_DeallocFPS` | Return | Discard a count of nine-byte entries from the Floating Point Stack. |
| [$43A2](calls/43.md#s43A2) | [00:221F](rom.md#p00221F) | `_DeallocFPS1` | Return | Lower the stack pointer by DE bytes, making the space reusable. |
| [$43A5](calls/43.md#s43A5) | [00:2229](rom.md#p002229) | `_AllocFPS` | Return | Reserve a count of nine-byte entries on the Floating Point Stack. |
| [$43A8](calls/43.md#s43A8) | [00:222C](rom.md#p00222C) | `_AllocFPS1` | Return | Reserve DE bytes on the Floating Point Stack. |
| [$43AB](calls/43.md#s43AB) | [00:2235](rom.md#p002235) | `_PushRealO6` | Return | Push the real value in OP6 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43AE](calls/43.md#s43AE) | [00:223A](rom.md#p00223A) | `_PushRealO5` | Return | Push the real value in OP5 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43B1](calls/43.md#s43B1) | [00:223F](rom.md#p00223F) | `_PushRealO4` | Return | Push the real value in OP4 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43B4](calls/43.md#s43B4) | [00:2244](rom.md#p002244) | `_PushRealO3` | Return | Push the real value in OP3 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43B7](calls/43.md#s43B7) | [00:2249](rom.md#p002249) | `_PushRealO2` | Return | Push the real value in OP2 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43BA](calls/43.md#s43BA) | [00:224E](rom.md#p00224E) | `_PushRealO1` | Return | Push the real value in OP1 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43BD](calls/43.md#s43BD) | [00:2251](rom.md#p002251) | `_PushReal` | Return | Push the nine bytes at HL onto the Floating Point Stack. |
| [$43C0](calls/43.md#s43C0) | [00:2265](rom.md#p002265) | `_PushOP5` | Return | Push the real value in OP5 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43C3](calls/43.md#s43C3) | [00:2273](rom.md#p002273) | `_PushOP3` | Return | Push the real value in OP3 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43C6](calls/43.md#s43C6) | [00:2286](rom.md#p002286) | `_PushMCplxO3` | Return | Push the two components in OP3 and OP4 onto the Floating Point Stack. |
| [$43C9](calls/43.md#s43C9) | [00:228B](rom.md#p00228B) | `_PushOP1` | Return | Push the real value in OP1 onto the Floating Point Stack. Its nine bytes become the new top entry. |
| [$43CC](calls/43.md#s43CC) | [00:2295](rom.md#p002295) | `_PushMCplxO1` | Return | Push the complex value in OP1 and OP2 onto the Floating Point Stack. |
| [$43CF](calls/43.md#s43CF) | [00:2298](rom.md#p002298) | `PushMCplx` | Return | Push two nine-byte components from eleven-byte slots starting at HL. |
| [$43D2](calls/43.md#s43D2) | [00:22AB](rom.md#p0022AB) | `_ExMCplxO1` | Return | Exchange the complex operand with the top two stack entries. |
| [$43D5](calls/43.md#s43D5) | [00:22BC](rom.md#p0022BC) | `_Exch9` | Return | Exchange two nine-byte values. |
| [$43D8](calls/43.md#s43D8) | [00:22C1](rom.md#p0022C1) | `_CpyTo1FPS11` | Return | Copy nine bytes from the nine-byte slot 108 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43DB](calls/43.md#s43DB) | [00:22CC](rom.md#p0022CC) | `_CpyTo2FPS5` | Return | Copy nine bytes from the nine-byte slot 54 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$43DE](calls/43.md#s43DE) | [00:22D1](rom.md#p0022D1) | `_CpyTo1FPS5` | Return | Copy nine bytes from the nine-byte slot 54 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43E1](calls/43.md#s43E1) | [00:22DC](rom.md#p0022DC) | `_CpyTo2FPS6` | Return | Copy nine bytes from the nine-byte slot 63 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$43E4](calls/43.md#s43E4) | [00:22E1](rom.md#p0022E1) | `_CpyTo1FPS6` | Return | Copy nine bytes from the nine-byte slot 63 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43E7](calls/43.md#s43E7) | [00:22EB](rom.md#p0022EB) | `_CpyTo2FPS7` | Return | Copy nine bytes from the nine-byte slot 72 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$43EA](calls/43.md#s43EA) | [00:22F0](rom.md#p0022F0) | `_CpyTo1FPS7` | Return | Copy nine bytes from the nine-byte slot 72 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43ED](calls/43.md#s43ED) | [00:22FA](rom.md#p0022FA) | `_CpyTo1FPS8` | Return | Copy nine bytes from the nine-byte slot 81 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43F0](calls/43.md#s43F0) | [00:22FF](rom.md#p0022FF) | `_CpyTo2FPS8` | Return | Copy nine bytes from the nine-byte slot 81 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$43F3](calls/43.md#s43F3) | [00:2309](rom.md#p002309) | `_CpyTo1FPS10` | Return | Copy nine bytes from the nine-byte slot 99 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43F6](calls/43.md#s43F6) | [00:2313](rom.md#p002313) | `_CpyTo1FPS9` | Return | Copy nine bytes from the nine-byte slot 90 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$43F9](calls/43.md#s43F9) | [00:231D](rom.md#p00231D) | `_CpyTo2FPS4` | Return | Copy nine bytes from the nine-byte slot 45 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$43FC](calls/43.md#s43FC) | [00:2327](rom.md#p002327) | `_CpyTo6FPS3` | Return | Copy nine bytes from the nine-byte slot 36 bytes below the Floating Point Stack pointer to OP6. The stack pointer stays in place. |
| [$43FF](calls/43.md#s43FF) | [00:232C](rom.md#p00232C) | `_CpyTo6FPS2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the Floating Point Stack pointer to OP6. The stack pointer stays in place. |

<a id="q44"></a>
## $44xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4402](calls/44.md#s4402) | [00:2331](rom.md#p002331) | `_CpyTo2FPS3` | Return | Copy nine bytes from the nine-byte slot 36 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$4405](calls/44.md#s4405) | [00:2336](rom.md#p002336) | `_CPYCTO1FPS3` | Return | Copy the two nine-byte stack entries starting at FPS3 into the OP1 and OP2 pair. |
| [$4408](calls/44.md#s4408) | [00:2339](rom.md#p002339) | `_CpyTo1FPS3` | Return | Copy nine bytes from the nine-byte slot 36 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$440B](calls/44.md#s440B) | [00:233C](rom.md#p00233C) | `_CPYFPS3` | Return | Copy the fourth nine-byte entry from the top of the Floating Point Stack to DE. |
| [$440E](calls/44.md#s440E) | [00:2343](rom.md#p002343) | `_CpyTo1FPS4` | Return | Copy nine bytes from the nine-byte slot 45 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$4411](calls/44.md#s4411) | [00:2348](rom.md#p002348) | `_CpyTo3FPS2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the Floating Point Stack pointer to OP3. The stack pointer stays in place. |
| [$4414](calls/44.md#s4414) | [00:234D](rom.md#p00234D) | `_CpyTo5FPST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the Floating Point Stack pointer to OP5. The stack pointer stays in place. |
| [$4417](calls/44.md#s4417) | [00:2352](rom.md#p002352) | `_CpyTo6FPST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the Floating Point Stack pointer to OP6. The stack pointer stays in place. |
| [$441A](calls/44.md#s441A) | [00:2357](rom.md#p002357) | `_CpyTo4FPST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the Floating Point Stack pointer to OP4. The stack pointer stays in place. |
| [$441D](calls/44.md#s441D) | [00:235C](rom.md#p00235C) | `_CpyTo3FPST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the Floating Point Stack pointer to OP3. The stack pointer stays in place. |
| [$4420](calls/44.md#s4420) | [00:2361](rom.md#p002361) | `_CpyTo2FPST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$4423](calls/44.md#s4423) | [00:2366](rom.md#p002366) | `_CpyTo1FPST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$4426](calls/44.md#s4426) | [00:2369](rom.md#p002369) | `_CPYFPST` | Return | Copy the top nine-byte stack entry to DE without popping it. |
| [$4429](calls/44.md#s4429) | [00:236E](rom.md#p00236E) | `_CpyStack` | Return | Copy the nine bytes immediately below the supplied stack address to DE. |
| [$442C](calls/44.md#s442C) | [00:2375](rom.md#p002375) | `_CpyTo3FPS1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the Floating Point Stack pointer to OP3. The stack pointer stays in place. |
| [$442F](calls/44.md#s442F) | [00:237A](rom.md#p00237A) | `_CpyTo2FPS1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$4432](calls/44.md#s4432) | [00:237F](rom.md#p00237F) | `_CpyTo1FPS1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$4435](calls/44.md#s4435) | [00:2382](rom.md#p002382) | `_CPYFPS1` | Return | Copy the second stack entry from the top to DE. |
| [$4438](calls/44.md#s4438) | [00:2389](rom.md#p002389) | `_CpyTo2FPS2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the Floating Point Stack pointer to OP2. The stack pointer stays in place. |
| [$443B](calls/44.md#s443B) | [00:238E](rom.md#p00238E) | `_CpyTo1FPS2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the Floating Point Stack pointer to OP1. The stack pointer stays in place. |
| [$443E](calls/44.md#s443E) | [00:2391](rom.md#p002391) | `_CPYFPS2` | Return | Copy the third stack entry from the top to DE. |
| [$4441](calls/44.md#s4441) | [00:2398](rom.md#p002398) | `_CpyO3ToFPST` | Return | Copy nine bytes from OP3 to the nine-byte slot 9 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4444](calls/44.md#s4444) | [00:239D](rom.md#p00239D) | `_CpyO2ToFPST` | Return | Copy nine bytes from OP2 to the nine-byte slot 9 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4447](calls/44.md#s4447) | [00:23A2](rom.md#p0023A2) | `_CpyO6ToFPST` | Return | Copy nine bytes from OP6 to the nine-byte slot 9 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$444A](calls/44.md#s444A) | [00:23A7](rom.md#p0023A7) | `_CpyO1ToFPST` | Return | Copy nine bytes from OP1 to the nine-byte slot 9 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$444D](calls/44.md#s444D) | [00:23AA](rom.md#p0023AA) | `_CpyToFPST` | Return | Replace the top stack entry with nine bytes from DE. |
| [$4450](calls/44.md#s4450) | [00:23AF](rom.md#p0023AF) | `_CpyToStack` | Return | Write nine bytes from DE into the slot below the supplied stack address. |
| [$4453](calls/44.md#s4453) | [00:23B7](rom.md#p0023B7) | `_CpyO3ToFPS1` | Return | Copy nine bytes from OP3 to the nine-byte slot 18 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4456](calls/44.md#s4456) | [00:23BC](rom.md#p0023BC) | `_CpyO5ToFPS1` | Return | Copy nine bytes from OP5 to the nine-byte slot 18 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4459](calls/44.md#s4459) | [00:23C1](rom.md#p0023C1) | `_CpyO2ToFPS1` | Return | Copy nine bytes from OP2 to the nine-byte slot 18 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$445C](calls/44.md#s445C) | [00:23C6](rom.md#p0023C6) | `_CpyO1ToFPS1` | Return | Copy nine bytes from OP1 to the nine-byte slot 18 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$445F](calls/44.md#s445F) | [00:23C9](rom.md#p0023C9) | `_CpyToFPS1` | Return | Replace the second stack entry from the top with the number at DE. |
| [$4462](calls/44.md#s4462) | [00:23D0](rom.md#p0023D0) | `_CpyO2ToFPS2` | Return | Copy nine bytes from OP2 to the nine-byte slot 27 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4465](calls/44.md#s4465) | [00:23D5](rom.md#p0023D5) | `_CpyO3ToFPS2` | Return | Copy nine bytes from OP3 to the nine-byte slot 27 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4468](calls/44.md#s4468) | [00:23DA](rom.md#p0023DA) | `_CpyO6ToFPS2` | Return | Copy nine bytes from OP6 to the nine-byte slot 27 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$446B](calls/44.md#s446B) | [00:23DF](rom.md#p0023DF) | `_CpyO1ToFPS2` | Return | Copy nine bytes from OP1 to the nine-byte slot 27 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$446E](calls/44.md#s446E) | [00:23E2](rom.md#p0023E2) | `_CpyToFPS2` | Return | Replace the third stack entry from the top with the number at DE. |
| [$4471](calls/44.md#s4471) | [00:23E9](rom.md#p0023E9) | `_CpyO5ToFPS3` | Return | Copy nine bytes from OP5 to the nine-byte slot 36 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4474](calls/44.md#s4474) | [00:23EE](rom.md#p0023EE) | `_CpyO2ToFPS3` | Return | Copy nine bytes from OP2 to the nine-byte slot 36 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4477](calls/44.md#s4477) | [00:23F3](rom.md#p0023F3) | `_CpyO1ToFPS3` | Return | Copy nine bytes from OP1 to the nine-byte slot 36 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$447A](calls/44.md#s447A) | [00:23F6](rom.md#p0023F6) | `_CpyToFPS3` | Return | Replace the fourth stack entry from the top with the number at DE. |
| [$447D](calls/44.md#s447D) | [00:23FD](rom.md#p0023FD) | `_CpyO1ToFPS6` | Return | Copy nine bytes from OP1 to the nine-byte slot 63 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4480](calls/44.md#s4480) | [00:2404](rom.md#p002404) | `_CpyO1ToFPS7` | Return | Copy nine bytes from OP1 to the nine-byte slot 72 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4483](calls/44.md#s4483) | [00:240E](rom.md#p00240E) | `_CpyO1ToFPS5` | Return | Copy nine bytes from OP1 to the nine-byte slot 54 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4486](calls/44.md#s4486) | [00:2418](rom.md#p002418) | `_CpyO2ToFPS4` | Return | Copy nine bytes from OP2 to the nine-byte slot 45 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$4489](calls/44.md#s4489) | [00:241D](rom.md#p00241D) | `_CpyO1ToFPS4` | Return | Copy nine bytes from OP1 to the nine-byte slot 45 bytes below the Floating Point Stack pointer. The stack pointer stays in place. |
| [$448C](calls/44.md#s448C) | [00:2427](rom.md#p002427) | `_ErrNotEnoughMem` | Return | Signal that the requested allocation does not fit in memory. |
| [$448F](calls/44.md#s448F) | [00:2436](rom.md#p002436) | `_FPSMINUS9` | Return | Locate the top nine-byte Floating Point Stack entry. |
| [$4492](calls/44.md#s4492) | [00:2439](rom.md#p002439) | `HLMinus9` | Return | Move HL back one nine-byte entry. |
| [$4495](calls/44.md#s4495) | [00:2527](rom.md#p002527) | `_ErrOverflow` | Error handler | Report a numeric overflow and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$4498](calls/44.md#s4498) | [00:252B](rom.md#p00252B) | `_ErrDivBy0` | Error handler | Report division by zero and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$449B](calls/44.md#s449B) | [00:252F](rom.md#p00252F) | `_ErrSingularMat` | Error handler | Report a singular matrix and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$449E](calls/44.md#s449E) | [00:2533](rom.md#p002533) | `_ErrDomain` | Error handler | Report an argument outside the function’s domain and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44A1](calls/44.md#s44A1) | [00:2537](rom.md#p002537) | `_ErrIncrement` | Error handler | Report an invalid increment and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44A4](calls/44.md#s44A4) | [00:253B](rom.md#p00253B) | `_ErrNon_Real` | Error handler | Report a nonreal result in Real mode and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44A7](calls/44.md#s44A7) | [00:253F](rom.md#p00253F) | `_ErrSyntax` | Error handler | Report a syntax error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44AA](calls/44.md#s44AA) | [00:2547](rom.md#p002547) | `_ErrDataType` | Error handler | Report an incorrect data type and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44AD](calls/44.md#s44AD) | [00:254F](rom.md#p00254F) | `_ErrArgument` | Error handler | Report an argument error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B0](calls/44.md#s44B0) | [00:2553](rom.md#p002553) | `_ErrDimMismatch` | Error handler | Report incompatible dimensions and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B3](calls/44.md#s44B3) | [00:2557](rom.md#p002557) | `_ErrDimension` | Error handler | Report an invalid dimension and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B6](calls/44.md#s44B6) | [00:255B](rom.md#p00255B) | `_ErrUndefined` | Error handler | Report an undefined variable and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44B9](calls/44.md#s44B9) | [00:255F](rom.md#p00255F) | `_ErrMemory` | Error handler | Report insufficient memory and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44BC](calls/44.md#s44BC) | [00:2567](rom.md#p002567) | `_ErrInvalid` | Error handler | Report an invalid operation and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44BF](calls/44.md#s44BF) | [00:257B](rom.md#p00257B) | `_ErrBreak` | Error handler | Report a user break and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44C2](calls/44.md#s44C2) | [00:257F](rom.md#p00257F) | `_ErrStat` | Error handler | Report a statistics error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44C5](calls/44.md#s44C5) | [00:2587](rom.md#p002587) | `_ErrSignChange` | Error handler | Report a missing sign change in the search interval and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44C8](calls/44.md#s44C8) | [00:258B](rom.md#p00258B) | `_ErrIterations` | Error handler | Report an exceeded iteration limit and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44CB](calls/44.md#s44CB) | [00:258F](rom.md#p00258F) | `_ErrBadGuess` | Error handler | Report an unsuitable initial guess and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44CE](calls/44.md#s44CE) | [00:2593](rom.md#p002593) | `_ErrTolTooSmall` | Error handler | Report a tolerance too small for the calculation and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44D1](calls/44.md#s44D1) | [00:2597](rom.md#p002597) | `_ErrStatPlot` | Error handler | Report a statistical plot error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44D4](calls/44.md#s44D4) | [00:25C7](rom.md#p0025C7) | `_ErrLinkXmit` | Error handler | Report a link transmission error and transfer control to the saved error handler. Execution does not resume at the next instruction. |
| [$44D7](calls/44.md#s44D7) | [00:25C9](rom.md#p0025C9) | `_JError` | Error handler | Transfer control to the OS error handler with the error code in A. |
| [$44DA](calls/44.md#s44DA) | [00:260B](rom.md#p00260B) | `_noErrorEntry` | Return | Enter the shared stack-restoration path without raising a new error. |
| [$44DD](calls/44.md#s44DD) | [00:260C](rom.md#p00260C) | `_pushErrorHandleR` | [Nested handlers](live.md#frames) | Install an error handler at HL. Resume the caller with a ten-byte error frame still on the hardware stack. |
| [$44E0](calls/44.md#s44E0) | [00:2632](rom.md#p002632) | `_popErrorHandleR` | Return | Remove the current error frame and reinstate the previous handler. |
| [$44E3](calls/44.md#s44E3) | [00:2642](rom.md#p002642) | `_StrCopy` | Return | Copy a zero-terminated string. |
| [$44E6](calls/44.md#s44E6) | [00:264A](rom.md#p00264A) | `StrCat` | Return | Append a string to the end of another string. |
| [$44E9](calls/44.md#s44E9) | [00:2654](rom.md#p002654) | `_isInSet` | Return | Test whether the supplied character belongs to a set. |
| [$44EC](calls/44.md#s44EC) | [19:69A1](rom.md#p1969A1) | `_sDone` | Return | Build the name of the current graph equation in OP1. |
| [$44EF](calls/44.md#s44EF) | [19:69B3](rom.md#p1969B3) | `_serrort` | Return | Build the equation name in OP1 from the supplied index. |
| [$44F2](calls/44.md#s44F2) | [00:2B71](rom.md#p002B71) | `OffPageJump` | Return | Transfer control through an inline bank and address descriptor. |
| [$44F5](calls/44.md#s44F5) | [00:2B9E](rom.md#p002B9E) | `_sUnderScr` | Return | Restore the saved page from the hardware stack on the return path. |
| [$44F8](calls/44.md#s44F8) | [00:2BA6](rom.md#p002BA6) | `_sFAIL` | Return | Transfer control to the target encoded after the calling instruction. |
| [$44FB](calls/44.md#s44FB) | [00:2BBD](rom.md#p002BBD) | `_sName` | Return | Scan application pages and report the page number. |
| [$44FE](calls/44.md#s44FE) | [01:55BC](rom.md#p0155BC) | `_sOK` | Return | Read an LCD data byte using the controller’s two-read sequence. |

<a id="q45"></a>
## $45xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4501](calls/45.md#s4501) | [01:55F4](rom.md#p0155F4) | `_PutMap` | Return | Draw one large-font character at the text cursor without advancing it. |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | `_PutC` | Return | Print a character and advance the text cursor. |
| [$4507](calls/45.md#s4507) | [01:5752](rom.md#p015752) | `_DispHL` | Return | Print the unsigned integer in HL in decimal. |
| [$450A](calls/45.md#s450A) | [01:5795](rom.md#p015795) | `_PutS` | Return | Print a zero-terminated string from HL until its end or the window boundary. |
| [$450D](calls/45.md#s450D) | [01:57AE](rom.md#p0157AE) | `_PutPSB` | Return | Print a length-prefixed string using its leading byte as the count. |
| [$4510](calls/45.md#s4510) | [01:57CF](rom.md#p0157CF) | `_PutPS` | Return | Print a length-prefixed string and advance past its bytes. |
| [$4513](calls/45.md#s4513) | [01:57E5](rom.md#p0157E5) | `_wputps` | Return | Print a length-prefixed string within the text window. |
| [$4516](calls/45.md#s4516) | [01:57F3](rom.md#p0157F3) | `_putbuf` | Return | Show the visible part of an edit buffer with an ellipsis for hidden text. |
| [$4519](calls/45.md#s4519) | [01:57F4](rom.md#p0157F4) | `_putbuf1` | Return | Display the editor’s clipped text with an ellipsis. |
| [$451C](calls/45.md#s451C) | [01:5897](rom.md#p015897) | `_wputc` | Return | Print a character at the window cursor. |
| [$451F](calls/45.md#s451F) | [01:5943](rom.md#p015943) | `_wputs` | Return | Print a string within the current text window. |
| [$4522](calls/45.md#s4522) | [01:5957](rom.md#p015957) | `WPutSEOL` | Return | Draw the string for the remainder of a window line. |
| [$4525](calls/45.md#s4525) | [01:5974](rom.md#p015974) | `_wdispEOL` | Return | Redraw the edit text from the cursor through the end of the line. |
| [$4528](calls/45.md#s4528) | [01:5999](rom.md#p015999) | `_whomeup` | Return | Move the window cursor to its origin. |
| [$452B](calls/45.md#s452B) | [01:59AC](rom.md#p0159AC) | `_setNumWindow` | Return | Initialize the numeric editing window from the current cursor position. |
| [$452E](calls/45.md#s452E) | [01:59E7](rom.md#p0159E7) | `_NewLine` | Return | Start a new line, scrolling the window if necessary. |
| [$4531](calls/45.md#s4531) | [01:5A63](rom.md#p015A63) | `_moveDown` | Return | Move the text position down one row. |
| [$4534](calls/45.md#s4534) | [01:5A71](rom.md#p015A71) | `_scrollUp` | Return | Scroll the current text area upward. |
| [$4537](calls/45.md#s4537) | [01:5AAF](rom.md#p015AAF) | `_shrinkWindow` | Return | Reduce the active text window. |
| [$453A](calls/45.md#s453A) | [01:5AC3](rom.md#p015AC3) | `_moveUp` | Return | Move the text position up one row. |
| [$453D](calls/45.md#s453D) | [01:5AF6](rom.md#p015AF6) | `_scrollDown` | Return | Scroll the current text area downward. |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | `_ClrLCDFull` | Return | Clear the entire LCD. |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | `_ClrLCD` | Return | Clear the LCD area selected by the display mode. |
| [$4546](calls/45.md#s4546) | [01:5BEE](rom.md#p015BEE) | `_ClrScrnFull` | Return | Clear the entire text display and its shadow. |
| [$4549](calls/45.md#s4549) | [01:5BF3](rom.md#p015BF3) | `_ClrScrn` | Return | Clear the current text display and its shadow. |
| [$454C](calls/45.md#s454C) | [01:5BFB](rom.md#p015BFB) | `_ClrTxtShd` | Return | Erase the saved large-font character grid in RAM. |
| [$454F](calls/45.md#s454F) | [01:5C09](rom.md#p015C09) | `ClrWindow` | Return | Clear the active text window. |
| [$4552](calls/45.md#s4552) | [01:5C51](rom.md#p015C51) | `_EraseEOL` | Return | Erase from the cursor to the end of the line. |
| [$4555](calls/45.md#s4555) | [01:5C80](rom.md#p015C80) | `EraseEOW` | Return | Erase from the cursor to the end of the window. |
| [$4558](calls/45.md#s4558) | [01:5C9F](rom.md#p015C9F) | `HomeUp` | Return | Move the text cursor to the home position. |
| [$455B](calls/45.md#s455B) | [01:5CAA](rom.md#p015CAA) | `_getcurloc` | Return | Locate the current cursor position in the text buffer. |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | `_VPutMap` | Return | Draw one variable-width character at the pen position. |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | `_VPutS` | Return | Print a zero-terminated small-font string. |
| [$4564](calls/45.md#s4564) | [01:5EAF](rom.md#p015EAF) | `_VPutSN` | Return | Draw a bounded number of small-font characters. |
| [$4567](calls/45.md#s4567) | [01:5EC1](rom.md#p015EC1) | `_vputsnG` | Return | Draw a counted small-font string on the graph path. |
| [$456A](calls/45.md#s456A) | [01:5F2E](rom.md#p015F2E) | `_vputsnT` | Return | Draw a counted small-font string on the text path. |
| [$456D](calls/45.md#s456D) | [01:5F59](rom.md#p015F59) | `_RunIndicOn` | Return | Enable the running indicator. |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | `_RunIndicOff` | Return | Disable the running indicator. |
| [$4573](calls/45.md#s4573) | [01:5FA8](rom.md#p015FA8) | `_saveCmdShadow` | Return | Save the command screen’s text shadow. |
| [$4576](calls/45.md#s4576) | [01:5FBD](rom.md#p015FBD) | `_saveShadow` | Return | Save the current text shadow. |
| [$4579](calls/45.md#s4579) | [01:5FF2](rom.md#p015FF2) | `_rstrShadow` | Return | Restore the saved text shadow. |
| [$457C](calls/45.md#s457C) | [01:6048](rom.md#p016048) | `_rstrpartial` | Return | Restore part of the saved display. |
| [$457F](calls/45.md#s457F) | [01:6055](rom.md#p016055) | `_rstrCurRow` | Return | Redraw the current text row. |
| [$4582](calls/45.md#s4582) | [01:6064](rom.md#p016064) | `_rstrUnderMenu` | Return | Restore the text under a menu. |
| [$4585](calls/45.md#s4585) | [01:6087](rom.md#p016087) | `_rstrbotrow` | Return | Restore the bottom text row. |
| [$4588](calls/45.md#s4588) | [01:6096](rom.md#p016096) | `_saveTR` | Return | Save the top-right display area. |
| [$458B](calls/45.md#s458B) | [01:60D3](rom.md#p0160D3) | `_restoreTR` | Return | Restore the top-right display area. |
| [$458E](calls/45.md#s458E) | [01:610D](rom.md#p01610D) | `_GetKeyPress` | Return | Convert a calculator token into its associated key code. |
| [$4591](calls/45.md#s4591) | [01:6113](rom.md#p016113) | `_GetTokLen` | Return | Determine the length associated with a calculator token. |
| [$4594](calls/45.md#s4594) | [01:6118](rom.md#p016118) | `_Get_Tok_Strng` | Return | Look up the display text for a token. |
| [$4597](calls/45.md#s4597) | [01:6130](rom.md#p016130) | `_GETTOKSTRING` | Return | Obtain a token’s printable string. |
| [$459A](calls/45.md#s459A) | [01:61E9](rom.md#p0161E9) | `_PUTBPATBUF2` | Return | Print a portion of the edit buffer. |
| [$459D](calls/45.md#s459D) | [01:61F1](rom.md#p0161F1) | `_PUTBPATBUF` | Return | Draw edit-buffer text at the current text position. |
| [$45A0](calls/45.md#s45A0) | [01:61F4](rom.md#p0161F4) | `_putbPAT` | Return | Draw a token in the editor near the insertion point. |
| [$45A3](calls/45.md#s45A3) | [01:6286](rom.md#p016286) | `_putcCheckScrolL` | Return | Print a character while checking for scrolling. |
| [$45A6](calls/45.md#s45A6) | [01:62BF](rom.md#p0162BF) | `_DispEOL` | Return | Draw the edit text after the cursor to the end of the line. |
| [$45A9](calls/45.md#s45A9) | [01:62F0](rom.md#p0162F0) | `_fdispEOL` | Return | Refresh the end of the line during editing. |
| [$45AC](calls/45.md#s45AC) | [01:6376](rom.md#p016376) | `_MAKEROWCMD` | Return | Convert a text row to an LCD row command. |
| [$45AF](calls/45.md#s45AF) | [01:637C](rom.md#p01637C) | `_TOTOSTRP` | Return | Copy characters into the conversion buffer up to its size limit. |
| [$45B2](calls/45.md#s45B2) | [01:6390](rom.md#p016390) | `_SETVARNAME` | Return | Build a variable prompt such as ABC=? from the name in OP1. |
| [$45B5](calls/45.md#s45B5) | [01:63D0](rom.md#p0163D0) | `_DispDone` | Return | Print Done at the right edge of the text window. |
| [$45B8](calls/45.md#s45B8) | [01:63E8](rom.md#p0163E8) | `_finishoutput` | Return | Finish the current text output operation. |
| [$45BB](calls/45.md#s45BB) | [05:797A](rom.md#p05797A) | `_curBlink` | Return | Update the blinking text cursor. |
| [$45BE](calls/45.md#s45BE) | [05:7994](rom.md#p057994) | `_CursorOff` | Return | Turn off the cursor. |
| [$45C1](calls/45.md#s45C1) | [05:79C3](rom.md#p0579C3) | `_hideCursor` | Return | Temporarily hide the displayed cursor. |
| [$45C4](calls/45.md#s45C4) | [05:7A44](rom.md#p057A44) | `_CursorOn` | Return | Enable the cursor. |
| [$45C7](calls/45.md#s45C7) | [05:7A54](rom.md#p057A54) | `_showCursor` | Return | Show the cursor at its current position. |
| [$45CA](calls/45.md#s45CA) | [01:6666](rom.md#p016666) | `_KeyToString` | Return | Find the display string for a key. |
| [$45CD](calls/45.md#s45CD) | [19:4E8E](rom.md#p194E8E) | `PullDownChk` | Return | Check the current pull-down menu state. |
| [$45D0](calls/45.md#s45D0) | [19:4EA9](rom.md#p194EA9) | `_MenuCatCommon` | Return | Process keys shared by menus and the catalog. |
| [$45D3](calls/45.md#s45D3) | [19:4ED6](rom.md#p194ED6) | `_ZIfCatalog` | Return | Select catalog context $45 in RAM. |
| [$45D6](calls/45.md#s45D6) | [19:5046](rom.md#p195046) | `_ZIfMatrixMenu` | Return | Check whether the current context permits the matrix menu path. |
| [$45D9](calls/45.md#s45D9) | [19:505A](rom.md#p19505A) | `_LoadMenuNum` | Return | Activate the menu selected by A. |
| [$45DC](calls/45.md#s45DC) | [19:505C](rom.md#p19505C) | `_LoadMenuNumL` | Return | Activate a numbered menu using L for its initial selection. |
| [$45DF](calls/45.md#s45DF) | [19:54FC](rom.md#p1954FC) | `_MenCatRet` | Return | Complete a menu selection and update the saved choice. |
| [$45E2](calls/45.md#s45E2) | [19:5845](rom.md#p195845) | `ClassifyMenuKey` | Return | Called from the menu editor and catalog paths. Converts $FF from the first helper to $FE. The second test can accept $40 or $5A with Z set. The alternate path tests for zero. Character-set interpretation remains open. |
| [$45E5](calls/45.md#s45E5) | [19:5883](rom.md#p195883) | `_MenuEdKey` | Return | Process a key while editing a menu selection. |
| [$45E8](calls/45.md#s45E8) | [19:5BD6](rom.md#p195BD6) | `SaveContextFlags` | Return | Copies appFlags, curFlags, curGStyle and the flag byte at IY+3 into $85E3–$85E6. The restore path at 19:5C08 restores the last two and falls through into $45EE for the first two. Calling $45EE alone restores only half the snapshot. |
| [$45EB](calls/45.md#s45EB) | [19:5BEF](rom.md#p195BEF) | `_notalphnum` | Return | Clear editing and cursor flags when changing contexts. |
| [$45EE](calls/45.md#s45EE) | [19:5C14](rom.md#p195C14) | `_SaveSavedFlags` | Return | Recover the saved application and cursor flags. |
| [$45F1](calls/45.md#s45F1) | [19:5C35](rom.md#p195C35) | `_SetMenuFlags` | Return | Test the current context before changing the menu flags. |
| [$45F4](calls/45.md#s45F4) | [19:5F16](rom.md#p195F16) | `_RstrSomeFlags` | Return | Display the name of a list from its token. |
| [$45F7](calls/45.md#s45F7) | [19:60EC](rom.md#p1960EC) | `_RstrOScreen` | Return | Restore the LCD image saved at $86EC. |
| [$45FA](calls/45.md#s45FA) | [19:610D](rom.md#p19610D) | `_SaveOScreen` | Return | Copy the LCD image into the 768-byte buffer at $86EC. |
| [$45FD](calls/45.md#s45FD) | [19:684B](rom.md#p19684B) | `_dispListName` | Return | Display a list name from the bytes at HL. |

<a id="q46"></a>
## $46xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4600](calls/46.md#s4600) | [19:686D](rom.md#p19686D) | `PrevContext` | Return | Check whether a previous context can be restored. |
| [$4603](calls/46.md#s4603) | [19:6880](rom.md#p196880) | `CompareContext` | Return | Compare A with the table of recognized context codes. |
| [$4606](calls/46.md#s4606) | [02:4000](rom.md#p024000) | `_AdrMRow` | Return | Find the first element of matrix row B. |
| [$4609](calls/46.md#s4609) | [02:4002](rom.md#p024002) | `_AdrMEle` | Return | Find the address of matrix element B,C using one-based indices. |
| [$460C](calls/46.md#s460C) | [02:402C](rom.md#p02402C) | `_GETMATOP1A` | Return | Read an element of the matrix pointed to by $84D7 into OP1. |
| [$460F](calls/46.md#s460F) | [02:403C](rom.md#p02403C) | `_GETM1TOOP1` | Return | Read an element of the first matrix into OP1 using saved indices. |
| [$4612](calls/46.md#s4612) | [02:4040](rom.md#p024040) | `_GETM1TOP1A` | Return | Read an element of the first matrix into OP1 using the supplied indices. |
| [$4615](calls/46.md#s4615) | [02:4044](rom.md#p024044) | `_GetMToOP1` | Return | Read row B, column C of the matrix at DE into OP1. |
| [$4618](calls/46.md#s4618) | [02:405E](rom.md#p02405E) | `_PUTTOM1A` | Return | Write OP1 into the selected element of the first matrix. |
| [$461B](calls/46.md#s461B) | [02:4068](rom.md#p024068) | `_PUTTOMA1` | Return | Write OP1 into the matrix addressed through $84D7. |
| [$461E](calls/46.md#s461E) | [02:406C](rom.md#p02406C) | `_PutToMat` | Return | Write OP1 into row B, column C of the matrix at DE. |
| [$4621](calls/46.md#s4621) | [02:4090](rom.md#p024090) | `_MAT_EL_DIV` | Return | Combine two matrices element by element. The tested operation subtracts the second from the first. |
| [$4624](calls/46.md#s4624) | [02:448F](rom.md#p02448F) | `_CMATFUN` | Return | Apply a selected operation to each matrix element. Operation zero negates the elements. |
| [$4627](calls/46.md#s4627) | [02:4639](rom.md#p024639) | `_ROWECH_POLY` | Return | Perform row reduction on a matrix in place. |
| [$462A](calls/46.md#s462A) | [02:464F](rom.md#p02464F) | `_ROWECHELON` | Return | Reduce the matrix by elementary row operations. |
| [$462D](calls/46.md#s462D) | [02:4785](rom.md#p024785) | `_AdrLEle` | Return | Calculate the address of one real list element from its one-based index. |
| [$4630](calls/46.md#s4630) | [02:479B](rom.md#p02479B) | `_GETL1TOOP1` | Return | Read the saved element of the first list into OP1. |
| [$4633](calls/46.md#s4633) | [02:479E](rom.md#p02479E) | `_GETL1TOP1A` | Return | Read element HL of the first list into OP1. |
| [$4636](calls/46.md#s4636) | [02:47A2](rom.md#p0247A2) | `_GetLToOP1` | Return | Read element HL of the list at DE into OP1. |
| [$4639](calls/46.md#s4639) | [02:47AE](rom.md#p0247AE) | `_GETL1TOOP2` | Return | Read the saved element of the first list into OP2. |
| [$463C](calls/46.md#s463C) | [02:47B1](rom.md#p0247B1) | `_GETL1TOP2A` | Return | Read element HL of the first list into OP2. |
| [$463F](calls/46.md#s463F) | [02:47C0](rom.md#p0247C0) | `_GETL2TOP1A` | Return | Read element HL of the second list into OP1. |
| [$4642](calls/46.md#s4642) | [02:47D8](rom.md#p0247D8) | `_PUTTOLA1` | Return | Store OP1 into the selected element of the first list. |
| [$4645](calls/46.md#s4645) | [02:47DC](rom.md#p0247DC) | `_PutToL` | Return | Write OP1 into element HL of the list at DE. |
| [$4648](calls/46.md#s4648) | [02:48F8](rom.md#p0248F8) | `_MAXMINLST` | Return | Find the position of an extreme value within a list range. |
| [$464B](calls/46.md#s464B) | [02:4950](rom.md#p024950) | `_LLOW` | Return | Find the minimum list value and its index. |
| [$464E](calls/46.md#s464E) | [02:495E](rom.md#p02495E) | `_LHIGH` | Return | Find the maximum list value and its index. |
| [$4651](calls/46.md#s4651) | [02:4969](rom.md#p024969) | `_LSUM` | Return | Add the selected list elements into OP1. |
| [$4654](calls/46.md#s4654) | [02:498C](rom.md#p02498C) | `CUMSUM` | Return | Write successive running totals to the destination list. |
| [$4657](calls/46.md#s4657) | [02:4B39](rom.md#p024B39) | `_ToFrac` | Return | Convert a decimal to a fraction with numerator in OP1 and denominator in OP2. |
| [$465A](calls/46.md#s465A) | [02:4CDB](rom.md#p024CDB) | `_SEQSET` | Return | Initialize a sequence calculation with the current and previous indices. |
| [$465D](calls/46.md#s465D) | [02:4D13](rom.md#p024D13) | `_SEQSOLVE` | Return | Prepare the sequence solver’s current and preceding indices. |
| [$4660](calls/46.md#s4660) | [02:4EB6](rom.md#p024EB6) | `_CMP_NUM_INIT` | Return | Count numeric slots before the end marker. |
| [$4663](calls/46.md#s4663) | [02:5028](rom.md#p025028) | `_BinOPExec` | Return | Evaluate a two-argument operation selected by A using a stacked operand and OP1. |
| [$4666](calls/46.md#s4666) | [02:577C](rom.md#p02577C) | `_EXMEAN1` | Return | Calculate the mean of the list values. |
| [$4669](calls/46.md#s4669) | [02:593E](rom.md#p02593E) | `_SET2MVLPTRS` | Return | Resolve two list or matrix names to their data pointers. |
| [$466C](calls/46.md#s466C) | [02:5985](rom.md#p025985) | `_SETMAT1` | Return | Locate the first matrix and record its dimensions. |
| [$466F](calls/46.md#s466F) | [02:59AF](rom.md#p0259AF) | `_CREATETLIST` | Return | Create a temporary result list. |
| [$4672](calls/46.md#s4672) | [02:59D8](rom.md#p0259D8) | `_UnOPExec` | Return | Evaluate a one-argument operation selected by the calculator token. |
| [$4675](calls/46.md#s4675) | [02:5FD9](rom.md#p025FD9) | `_ThreeExec` | Return | Dispatch a three-argument operation, including numerical differentiation. |
| [$4678](calls/46.md#s4678) | [02:6333](rom.md#p026333) | `_RESTOREERRNO` | Error handler | Restore the saved error number and transfer to the handler. |
| [$467B](calls/46.md#s467B) | [02:639C](rom.md#p02639C) | `_FourExec` | Return | Dispatch a four-argument operation, including normal distribution calculations. |
| [$467E](calls/46.md#s467E) | [02:64C6](rom.md#p0264C6) | `_FiveExec` | Return | Dispatch a five-argument operation, including numerical integration. |
| [$4681](calls/46.md#s4681) | [00:28FD](rom.md#p0028FD) | `_CPYTO2ES1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$4684](calls/46.md#s4684) | [00:2902](rom.md#p002902) | `_CPYTO6ES1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the expression stack pointer at $9302 to OP6. The stack pointer stays in place. |
| [$4687](calls/46.md#s4687) | [00:2907](rom.md#p002907) | `_CPYTO1ES1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$468A](calls/46.md#s468A) | [00:2910](rom.md#p002910) | `_CPYTO3ES1` | Return | Copy nine bytes from the nine-byte slot 18 bytes below the expression stack pointer at $9302 to OP3. The stack pointer stays in place. |
| [$468D](calls/46.md#s468D) | [00:2915](rom.md#p002915) | `_CPYTO3ES2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the expression stack pointer at $9302 to OP3. The stack pointer stays in place. |
| [$4690](calls/46.md#s4690) | [00:291A](rom.md#p00291A) | `_CPYTO2ES2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$4693](calls/46.md#s4693) | [00:291F](rom.md#p00291F) | `_CPYTO1ES2` | Return | Copy nine bytes from the nine-byte slot 27 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$4696](calls/46.md#s4696) | [00:292D](rom.md#p00292D) | `_CPYTO2ES3` | Return | Copy nine bytes from the nine-byte slot 36 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$4699](calls/46.md#s4699) | [00:2935](rom.md#p002935) | `_CPYTO1ES3` | Return | Copy nine bytes from the nine-byte slot 36 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$469C](calls/46.md#s469C) | [00:2940](rom.md#p002940) | `_CPYTO3ES4` | Return | Copy nine bytes from the nine-byte slot 45 bytes below the expression stack pointer at $9302 to OP3. The stack pointer stays in place. |
| [$469F](calls/46.md#s469F) | [00:2945](rom.md#p002945) | `_CPYTO6ES3` | Return | Copy nine bytes from the nine-byte slot 36 bytes below the expression stack pointer at $9302 to OP6. The stack pointer stays in place. |
| [$46A2](calls/46.md#s46A2) | [00:294A](rom.md#p00294A) | `_CPYTO2ES4` | Return | Copy nine bytes from the nine-byte slot 45 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46A5](calls/46.md#s46A5) | [00:294F](rom.md#p00294F) | `_CPYTO1ES4` | Return | Copy nine bytes from the nine-byte slot 45 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46A8](calls/46.md#s46A8) | [00:2956](rom.md#p002956) | `_CPYTO2ES5` | Return | Copy nine bytes from the nine-byte slot 54 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46AB](calls/46.md#s46AB) | [00:295B](rom.md#p00295B) | `_CPYTO1ES5` | Return | Copy nine bytes from the nine-byte slot 54 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46AE](calls/46.md#s46AE) | [00:2962](rom.md#p002962) | `_CPYTO4EST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the expression stack pointer at $9302 to OP4. The stack pointer stays in place. |
| [$46B1](calls/46.md#s46B1) | [00:2967](rom.md#p002967) | `_CPYTO2EST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46B4](calls/46.md#s46B4) | [00:296C](rom.md#p00296C) | `_CPYTO1EST` | Return | Copy nine bytes from the nine-byte slot 9 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46B7](calls/46.md#s46B7) | [00:2975](rom.md#p002975) | `_CPYTO2ES6` | Return | Copy nine bytes from the nine-byte slot 63 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46BA](calls/46.md#s46BA) | [00:297A](rom.md#p00297A) | `_CPYTO1ES6` | Return | Copy nine bytes from the nine-byte slot 63 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46BD](calls/46.md#s46BD) | [00:2981](rom.md#p002981) | `_CPYTO2ES7` | Return | Copy nine bytes from the nine-byte slot 72 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46C0](calls/46.md#s46C0) | [00:2986](rom.md#p002986) | `_CPYTO1ES7` | Return | Copy nine bytes from the nine-byte slot 72 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46C3](calls/46.md#s46C3) | [00:298D](rom.md#p00298D) | `_CPYTO2ES8` | Return | Copy nine bytes from the nine-byte slot 81 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46C6](calls/46.md#s46C6) | [00:2992](rom.md#p002992) | `_CPYTO1ES8` | Return | Copy nine bytes from the nine-byte slot 81 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46C9](calls/46.md#s46C9) | [00:2999](rom.md#p002999) | `_CPYTO1ES9` | Return | Copy nine bytes from the nine-byte slot 90 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46CC](calls/46.md#s46CC) | [00:299E](rom.md#p00299E) | `_CPYTO2ES9` | Return | Copy nine bytes from the nine-byte slot 90 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46CF](calls/46.md#s46CF) | [00:29AA](rom.md#p0029AA) | `_CPYTO2ES10` | Return | Copy nine bytes from the nine-byte slot 99 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46D2](calls/46.md#s46D2) | [00:29AF](rom.md#p0029AF) | `_CPYTO1ES10` | Return | Copy nine bytes from the nine-byte slot 99 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46D5](calls/46.md#s46D5) | [00:29B6](rom.md#p0029B6) | `_CPYTO2ES11` | Return | Copy nine bytes from the nine-byte slot 108 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46D8](calls/46.md#s46D8) | [00:29BB](rom.md#p0029BB) | `_CPYTO1ES11` | Return | Copy nine bytes from the nine-byte slot 108 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46DB](calls/46.md#s46DB) | [00:29C2](rom.md#p0029C2) | `_CPYTO2ES12` | Return | Copy nine bytes from the nine-byte slot 117 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46DE](calls/46.md#s46DE) | [00:29C7](rom.md#p0029C7) | `_CPYTO1ES12` | Return | Copy nine bytes from the nine-byte slot 117 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46E1](calls/46.md#s46E1) | [00:29CE](rom.md#p0029CE) | `_CPYTO2ES13` | Return | Copy nine bytes from the nine-byte slot 126 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46E4](calls/46.md#s46E4) | [00:29D3](rom.md#p0029D3) | `_CPYTO1ES13` | Return | Copy nine bytes from the nine-byte slot 126 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46E7](calls/46.md#s46E7) | [00:29DA](rom.md#p0029DA) | `_CPYTO1ES14` | Return | Copy nine bytes from the nine-byte slot 135 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46EA](calls/46.md#s46EA) | [00:29E1](rom.md#p0029E1) | `_CPYTO1ES16` | Return | Copy nine bytes from the nine-byte slot 153 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46ED](calls/46.md#s46ED) | [00:29E8](rom.md#p0029E8) | `_CPYTO1ES17` | Return | Copy nine bytes from the nine-byte slot 162 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46F0](calls/46.md#s46F0) | [00:29EF](rom.md#p0029EF) | `_CPYTO1ES18` | Return | Copy nine bytes from the nine-byte slot 171 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46F3](calls/46.md#s46F3) | [00:29FA](rom.md#p0029FA) | `_CPYTO1ES15` | Return | Copy nine bytes from the nine-byte slot 144 bytes below the expression stack pointer at $9302 to OP1. The stack pointer stays in place. |
| [$46F6](calls/46.md#s46F6) | [00:2A01](rom.md#p002A01) | `_CPYTO2ES15` | Return | Copy nine bytes from the nine-byte slot 144 bytes below the expression stack pointer at $9302 to OP2. The stack pointer stays in place. |
| [$46F9](calls/46.md#s46F9) | [00:2A0B](rom.md#p002A0B) | `_CPYO1TOEST` | Return | Copy nine bytes from OP1 to the nine-byte slot 9 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$46FC](calls/46.md#s46FC) | [00:2A14](rom.md#p002A14) | `_CPYO1TOES1` | Return | Copy nine bytes from OP1 to the nine-byte slot 18 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$46FF](calls/46.md#s46FF) | [00:2A26](rom.md#p002A26) | `_CPYO6TOES1` | Return | Copy nine bytes from OP6 to the nine-byte slot 18 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |

<a id="q47"></a>
## $47xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4702](calls/47.md#s4702) | [00:2A2B](rom.md#p002A2B) | `_CPYO6TOES3` | Return | Copy nine bytes from OP6 to the nine-byte slot 36 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4705](calls/47.md#s4705) | [00:2A32](rom.md#p002A32) | `_CPYO1TOES2` | Return | Copy nine bytes from OP1 to the nine-byte slot 27 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4708](calls/47.md#s4708) | [00:2A36](rom.md#p002A36) | `_CPYO2TOES2` | Return | Copy nine bytes from OP2 to the nine-byte slot 27 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$470B](calls/47.md#s470B) | [00:2A3D](rom.md#p002A3D) | `_CPYO1TOES3` | Return | Copy nine bytes from OP1 to the nine-byte slot 36 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$470E](calls/47.md#s470E) | [00:2A41](rom.md#p002A41) | `CopyOP1ToES4` | Return | The shifted Wilson address $470D lies inside a descriptor. The aligned selector loads C=$2D and reaches $23AF with DE=OP1. It stores nine bytes at the pointer in $9302 minus 45. Both the source and the pointer remain unchanged. |
| [$4711](calls/47.md#s4711) | [00:2A45](rom.md#p002A45) | `_CPYO1TOES5` | Return | Copy nine bytes from OP1 to the nine-byte slot 54 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4714](calls/47.md#s4714) | [00:2A49](rom.md#p002A49) | `_CPYO1TOES6` | Return | Copy nine bytes from OP1 to the nine-byte slot 63 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4717](calls/47.md#s4717) | [00:2A4D](rom.md#p002A4D) | `_CPYO1TOES7` | Return | Copy nine bytes from OP1 to the nine-byte slot 72 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$471A](calls/47.md#s471A) | [00:2A59](rom.md#p002A59) | `_CPYO2TOES4` | Return | Copy nine bytes from OP2 to the nine-byte slot 45 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$471D](calls/47.md#s471D) | [00:2A5D](rom.md#p002A5D) | `_CPYO2TOES5` | Return | Copy nine bytes from OP2 to the nine-byte slot 54 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4720](calls/47.md#s4720) | [00:2A61](rom.md#p002A61) | `_CPYO2TOES6` | Return | Copy nine bytes from OP2 to the nine-byte slot 63 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4723](calls/47.md#s4723) | [00:2A65](rom.md#p002A65) | `_CPYO2TOES7` | Return | Copy nine bytes from OP2 to the nine-byte slot 72 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4726](calls/47.md#s4726) | [00:2A69](rom.md#p002A69) | `_CPYO2TOES8` | Return | Copy nine bytes from OP2 to the nine-byte slot 81 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4729](calls/47.md#s4729) | [00:2A6D](rom.md#p002A6D) | `_CPYO2TOES9` | Return | Copy nine bytes from OP2 to the nine-byte slot 90 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$472C](calls/47.md#s472C) | [00:2A79](rom.md#p002A79) | `_CPYO1TOES8` | Return | Copy nine bytes from OP1 to the nine-byte slot 81 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$472F](calls/47.md#s472F) | [00:2A7D](rom.md#p002A7D) | `_CPYO1TOES9` | Return | Copy nine bytes from OP1 to the nine-byte slot 90 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4732](calls/47.md#s4732) | [00:2A81](rom.md#p002A81) | `_CPYO1TOES10` | Return | Copy nine bytes from OP1 to the nine-byte slot 99 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4735](calls/47.md#s4735) | [00:2A85](rom.md#p002A85) | `_CPYO1TOES11` | Return | Copy nine bytes from OP1 to the nine-byte slot 108 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4738](calls/47.md#s4738) | [00:2A89](rom.md#p002A89) | `_CPYO1TOES12` | Return | Copy nine bytes from OP1 to the nine-byte slot 117 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$473B](calls/47.md#s473B) | [00:2A91](rom.md#p002A91) | `_CPYO1TOES13` | Return | Copy nine bytes from OP1 to the nine-byte slot 126 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$473E](calls/47.md#s473E) | [00:2A95](rom.md#p002A95) | `_CPYO1TOES14` | Return | Copy nine bytes from OP1 to the nine-byte slot 135 bytes below the expression stack pointer at $9302. The stack pointer stays in place. |
| [$4741](calls/47.md#s4741) | [02:6590](rom.md#p026590) | `_CPYO1TOES15` | Return | Pops a real argument, checks the equation length and selects X, T or θ from name bits. The scalar Y₁ test uses X, evaluates the expression at the supplied argument and restores X. The list path remains untested. |
| [$4744](calls/47.md#s4744) | [03:4315](rom.md#p034315) | `_EVALF3A` | Return | Read and consume the pending key and scan-code latches. |
| [$4747](calls/47.md#s4747) | [03:43C1](rom.md#p0343C1) | `_GetK` | Return | Display a title on the first row and move the text window below it. |
| [$474A](calls/47.md#s474A) | [03:44F5](rom.md#p0344F5) | `_setTitlE` | Return | Render the name and value of the current window setting. |
| [$474D](calls/47.md#s474D) | [03:4616](rom.md#p034616) | `_dispVarVal` | Return | Redraw the contents of an edit field with the insertion gap at its beginning. |
| [$4750](calls/47.md#s4750) | [03:464A](rom.md#p03464A) | `_RecallEd` | Return | Set up the temporary @ equation for editing. |
| [$4753](calls/47.md#s4753) | [03:465E](rom.md#p03465E) | `_createNumEditBuf` | Return | Allocate the numeric edit buffer as a temporary equation named @. |
| [$4756](calls/47.md#s4756) | [03:4671](rom.md#p034671) | `CallCommonPreserveAF` | Return | Pushes AF, calls the common handler at 03:481D, restores AF and returns. The handler can still change other registers or memory. |
| [$4759](calls/47.md#s4759) | [03:481D](rom.md#p03481D) | `_CallCommon` | Return | Apply an editor key to the active field. |
| [$475C](calls/47.md#s475C) | [03:4866](rom.md#p034866) | `_CommonKeys` | Return | Move the editing position left and repaint the visible text. |
| [$475F](calls/47.md#s475F) | [03:4933](rom.md#p034933) | `_Leftmore` | Return | Remove the token after the insertion point and redraw the remainder. |
| [$4762](calls/47.md#s4762) | [03:49C9](rom.md#p0349C9) | `_fDel` | Return | Clear the edit field and move the cursor to its beginning. |
| [$4765](calls/47.md#s4765) | [03:49DE](rom.md#p0349DE) | `_fClear` | Return | Translate a key into an editor token and insert it. |
| [$4768](calls/47.md#s4768) | [03:49E1](rom.md#p0349E1) | `_finsDisp` | Return | Insert a token at the cursor and redraw the edited line. |
| [$476B](calls/47.md#s476B) | [03:4A51](rom.md#p034A51) | `_FinsDisp02` | Return | Temporarily reposition the cursor during an editor update. |
| [$476E](calls/47.md#s476E) | [03:4A8B](rom.md#p034A8B) | `_CloseEditBufNoR` | Return | Close the editor, return the unused gap to free RAM and clear editOpen. |
| [$4771](calls/47.md#s4771) | [03:4AF2](rom.md#p034AF2) | `_ReleaseBuffer` | Return | Delete the numeric edit buffer named @ and remove its Symbol Table entry. Its space is available for reuse. |
| [$4774](calls/47.md#s4774) | [03:4B1C](rom.md#p034B1C) | `_varnameToOP1hl` | Return | Reconstruct the name in OP1 from a Symbol Table entry addressed by HL. |
| [$4777](calls/47.md#s4777) | [03:4B4D](rom.md#p034B4D) | `_nameToOP1` | Return | Read the edited variable’s name from the Symbol Table into OP1. |
| [$477A](calls/47.md#s477A) | [03:4B7C](rom.md#p034B7C) | `_numPPutAway` | Return | Save the numeric editor’s cursor and display settings. |
| [$477D](calls/47.md#s477D) | [03:4C83](rom.md#p034C83) | `_numRedisp` | Return | Restore the numeric editor’s saved display settings. |
| [$4780](calls/47.md#s4780) | [03:4C95](rom.md#p034C95) | `_numError02` | Return | Refresh the current field after a numeric editing error. |
| [$4783](calls/47.md#s4783) | [03:4D6B](rom.md#p034D6B) | `_Load_SFont` | Return | Load a small-font glyph into RAM. |
| [$4786](calls/47.md#s4786) | [03:4D99](rom.md#p034D99) | `_SFont_Len` | Return | Measure a small-font glyph. The tested ROM returns the pixel width in B. |
| [$4789](calls/47.md#s4789) | [03:57E3](rom.md#p0357E3) | `_InitNumVec` | Return | Install the numeric editor’s context routines. |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | `_SetXXOP1` | Return | Convert the unsigned byte A into a TI real in OP1. |
| [$478F](calls/47.md#s478F) | [03:5996](rom.md#p035996) | `_SetXXOP2` | Return | Convert A into a TI real in OP2. |
| [$4792](calls/47.md#s4792) | [03:59B1](rom.md#p0359B1) | `_SetXXXXOP2` | Return | Convert the unsigned word HL into a TI real in OP2. |
| [$4795](calls/47.md#s4795) | [03:5A23](rom.md#p035A23) | `_UCLineS` | Return | Erase a line using four coordinates on the Floating Point Stack. |
| [$4798](calls/47.md#s4798) | [03:5A3B](rom.md#p035A3B) | `_CLine` | Return | Draw a line between two points supplied in the operand registers. |
| [$479B](calls/47.md#s479B) | [03:5A47](rom.md#p035A47) | `_CLineS` | Return | Draw a line using four stacked real coordinates. |
| [$479E](calls/47.md#s479E) | [03:5D41](rom.md#p035D41) | `_XRootY` | Return | Take the OP1-th root of OP2. |
| [$47A1](calls/47.md#s47A1) | [03:5D53](rom.md#p035D53) | `_YToX` | Return | Raise OP2 to the power in OP1. |
| [$47A4](calls/47.md#s47A4) | [03:6006](rom.md#p036006) | `_ZmStats` | Return | Scale the graph window to fit statistical plots. |
| [$47A7](calls/47.md#s47A7) | [03:63AF](rom.md#p0363AF) | `_POINT_STAT_HLP` | Return | Process a point on a statistical plot. |
| [$47AA](calls/47.md#s47AA) | [03:6400](rom.md#p036400) | `_DRAWSPLOT` | Return | Draw a statistical plot. |
| [$47AD](calls/47.md#s47AD) | [03:66A0](rom.md#p0366A0) | `_INITNEWTRACEP` | Return | Initialize tracing at a new plot point. |
| [$47B0](calls/47.md#s47B0) | [03:67FF](rom.md#p0367FF) | `_SPLOTCOORD` | Return | Calculate coordinates for a statistical plot point. |
| [$47B3](calls/47.md#s47B3) | [03:687F](rom.md#p03687F) | `_SPLOTRIGHT` | Return | Move the trace position right on a statistical plot. |
| [$47B6](calls/47.md#s47B6) | [03:68D6](rom.md#p0368D6) | `_SPLOTLEFT` | Return | Move the trace position left on a statistical plot. |
| [$47B9](calls/47.md#s47B9) | [03:6933](rom.md#p036933) | `_CMPBOXINFO` | Return | Test whether the plot type uses box-plot information. |
| [$47BC](calls/47.md#s47BC) | [03:6980](rom.md#p036980) | `_NEXTPLOT` | Return | Select the next statistical plot. |
| [$47BF](calls/47.md#s47BF) | [03:6991](rom.md#p036991) | `_PREVPLOT` | Return | Select the preceding statistical plot. |
| [$47C2](calls/47.md#s47C2) | [03:69A0](rom.md#p0369A0) | `_CLRPREVPLOT` | Return | Discard the previous plot’s temporary stack entries according to plot type and restore its number. |
| [$47C5](calls/47.md#s47C5) | [03:69C6](rom.md#p0369C6) | `_PUT_INDEX_LST` | Return | Store an index in a list of element positions. |
| [$47C8](calls/47.md#s47C8) | [03:69DA](rom.md#p0369DA) | `_GET_INDEX_LST` | Return | Read an index from a list of element positions. |
| [$47CB](calls/47.md#s47CB) | [03:69F7](rom.md#p0369F7) | `_HEAP_SORT` | Return | Sort a list of element indices while leaving the source values in place. |
| [$47CE](calls/47.md#s47CE) | [03:6B0C](rom.md#p036B0C) | `_StoGDB2` | Return | Save the graph database settings. |
| [$47D1](calls/47.md#s47D1) | [03:6C1F](rom.md#p036C1F) | `_RclGDB2` | Return | Recall graph settings from a graph database. |
| [$47D4](calls/47.md#s47D4) | [03:6E1E](rom.md#p036E1E) | `_CircCmd` | Return | Process the circle drawing command. |
| [$47D7](calls/47.md#s47D7) | [03:6EDD](rom.md#p036EDD) | `_GrphCirc` | Return | Draw a circle on the graph. |
| [$47DA](calls/47.md#s47DA) | [03:6F8B](rom.md#p036F8B) | `_Mov18B` | Return | Copy 18 consecutive bytes from the address in HL to the address in DE. |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | `_DarkLine` | Return | Draw a dark line on the graph. |
| [$47E0](calls/47.md#s47E0) | [04:4029](rom.md#p044029) | `_ILine` | Return | Draw a line using integer pixel coordinates. |
| [$47E3](calls/47.md#s47E3) | [04:4157](rom.md#p044157) | `_IPoint` | Return | Apply the selected operation to one pixel at B,C. |
| [$47E6](calls/47.md#s47E6) | [04:431B](rom.md#p04431B) | `ProcessSlotPair` | Return | Call $47E9 on FPS + DE. If Z, process the preceding nine-byte slot too. |
| [$47E9](calls/47.md#s47E9) | [04:4329](rom.md#p044329) | `ProcessSlot` | Return | Bit 5 at HL skips the operation when set. Otherwise load the slot through RST $20 and call $3E59. Exponents below $E4 take the writeback path. The other branch sets bit 5 and increments H. The numeric transformation still needs verification. |
| [$47EC](calls/47.md#s47EC) | [04:4343](rom.md#p044343) | `_CheckTOP` | Return | Check whether the pair of coordinates on top of the Floating Point Stack lies in the graph window. |
| [$47EF](calls/47.md#s47EF) | [04:434D](rom.md#p04434D) | `_CheckXY` | Return | Check the coordinates at DE and HL against the graph window. |
| [$47F2](calls/47.md#s47F2) | [04:438A](rom.md#p04438A) | `_DarkPnt` | Return | Turn on the point specified by OP1 and OP2. |
| [$47F5](calls/47.md#s47F5) | [04:4391](rom.md#p044391) | `_CPointS` | Return | Plot the point specified by the top two real values on the stack. |
| [$47F8](calls/47.md#s47F8) | [04:43B3](rom.md#p0443B3) | `_WTOV` | Return | Convert world coordinates to graph pixel positions. |
| [$47FB](calls/47.md#s47FB) | [04:43BF](rom.md#p0443BF) | `_VtoWHLDE` | Return | Convert graph pixel positions to world coordinates. |
| [$47FE](calls/47.md#s47FE) | [04:43CD](rom.md#p0443CD) | `_Xitof` | Return | Convert an integer horizontal position into a real X coordinate. |

<a id="q48"></a>
## $48xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4801](calls/48.md#s4801) | [04:441F](rom.md#p04441F) | `_YftoI` | Return | Convert a real Y coordinate to its vertical graph position. |
| [$4804](calls/48.md#s4804) | [04:442B](rom.md#p04442B) | `_XftoI` | Return | Convert a real X coordinate to its horizontal graph position. |
| [$4807](calls/48.md#s4807) | [04:44E4](rom.md#p0444E4) | `_TraceOff` | Return | Turn off graph tracing. |
| [$480A](calls/48.md#s480A) | [04:4543](rom.md#p044543) | `_GrRedisp` | Return | Request a refresh of the graph display. |
| [$480D](calls/48.md#s480D) | [04:4764](rom.md#p044764) | `_GDISPTOKEN` | Return | Update graph display state for the selected token. |
| [$4810](calls/48.md#s4810) | [04:47BC](rom.md#p0447BC) | `_GRDECODA` | Return | Prepare the coordinate readout for the current graph mode. |
| [$4813](calls/48.md#s4813) | [04:48BB](rom.md#p0448BB) | `_LABCOOR` | Return | Update the labels attached to the graph coordinates. |
| [$4816](calls/48.md#s4816) | [04:48BE](rom.md#p0448BE) | `_COORDISP` | Return | Display coordinates according to the active trace mode. |
| [$4819](calls/48.md#s4819) | [04:4D37](rom.md#p044D37) | `_TMPEQUNOSRC` | Return | Create a temporary equation without a source reference. |
| [$481C](calls/48.md#s481C) | [04:5B9D](rom.md#p045B9D) | `_GRLABELS` | Return | Draw the axis labels on the graph. |
| [$481F](calls/48.md#s481F) | [04:5BB7](rom.md#p045BB7) | `_YPIXSET` | Return | Convert OP1 to a vertical pixel and limit it to the visible graph rows. |
| [$4822](calls/48.md#s4822) | [04:5C0B](rom.md#p045C0B) | `_XPIXSET` | Return | Convert OP1 to a horizontal pixel and limit it to the visible graph columns. |
| [$4825](calls/48.md#s4825) | [04:5C59](rom.md#p045C59) | `_COPYRNG` | Return | Save all six graph range and scale values for Zoom Previous. |
| [$4828](calls/48.md#s4828) | [04:5C69](rom.md#p045C69) | `_VALCUR` | Return | Update the flags indicating whether the graph cursor is valid. |
| [$482B](calls/48.md#s482B) | [04:5CAD](rom.md#p045CAD) | `_GRPUTAWAY` | Return | Put away the graph screen before switching context. |
| [$482E](calls/48.md#s482E) | [04:5CDA](rom.md#p045CDA) | `_RSTGFLAGS` | Return | Restore graph display flags. |
| [$4831](calls/48.md#s4831) | [04:5D0E](rom.md#p045D0E) | `_GRReset` | Return | Reset both current and user-defined graph windows. |
| [$4834](calls/48.md#s4834) | [04:5D71](rom.md#p045D71) | `_XYCENT` | Return | Determine the center of the graph window. |
| [$4837](calls/48.md#s4837) | [03:6FFF](rom.md#p036FFF) | `_ZOOMXYCMD` | Return | Zoom the graph using separate horizontal and vertical factors. |
| [$483A](calls/48.md#s483A) | [04:5DC2](rom.md#p045DC2) | `_CPTDELY` | Return | Calculate the vertical distance represented by one pixel. |
| [$483D](calls/48.md#s483D) | [04:5E1F](rom.md#p045E1F) | `_CPTDELX` | Return | Calculate the horizontal distance represented by one pixel. |
| [$4840](calls/48.md#s4840) | [04:5E6A](rom.md#p045E6A) | `_SetFuncM` | Return | Select function graphing mode. |
| [$4843](calls/48.md#s4843) | [04:5E78](rom.md#p045E78) | `_SetSeqM` | Return | Select sequence graphing mode. |
| [$4846](calls/48.md#s4846) | [04:5E85](rom.md#p045E85) | `_SetPolM` | Return | Select polar graphing mode. |
| [$4849](calls/48.md#s4849) | [04:5E92](rom.md#p045E92) | `_SetParM` | Return | Select parametric graphing mode. |
| [$484C](calls/48.md#s484C) | [04:5E9F](rom.md#p045E9F) | `_ZmInt` | Return | Set an integer grid centered at the supplied point. |
| [$484F](calls/48.md#s484F) | [04:5F18](rom.md#p045F18) | `_ZmDecml` | Return | Set the decimal zoom window with a tenth of a unit per pixel. |
| [$4852](calls/48.md#s4852) | [04:5F45](rom.md#p045F45) | `_ZmPrev` | Return | Exchange current and previous graph windows. |
| [$4855](calls/48.md#s4855) | [04:5F61](rom.md#p045F61) | `_ZmUsr` | Return | Recall the saved user window and scales. |
| [$4858](calls/48.md#s4858) | [04:5FB5](rom.md#p045FB5) | `_SETUZM` | Return | Save the current range and scales as the user window. |
| [$485B](calls/48.md#s485B) | [04:5FB8](rom.md#p045FB8) | `_ZmFit` | Return | Run the ZoomFit calculation for the selected graph. |
| [$485E](calls/48.md#s485E) | [04:602B](rom.md#p04602B) | `_ZmSquare` | Return | Choose equal physical scales on both axes. |
| [$4861](calls/48.md#s4861) | [04:60A3](rom.md#p0460A3) | `_ZmTrig` | Return | Set a trigonometric window appropriate to the angle mode. |
| [$4864](calls/48.md#s4864) | [04:60DB](rom.md#p0460DB) | `_SetXMinMax` | Return | Set the horizontal graph limits. |
| [$4867](calls/48.md#s4867) | [04:60F4](rom.md#p0460F4) | `_ZooDefault` | Return | Apply the default graph window. |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | `_GrBufCpy` | Return | Copy the graph buffer to the LCD. |
| [$486D](calls/48.md#s486D) | [04:61D7](rom.md#p0461D7) | `_DRAWSPLITLINE` | Return | Draw the divider between parts of a split screen. |
| [$4870](calls/48.md#s4870) | [04:6202](rom.md#p046202) | `_RestoreDisp` | Return | Refresh the LCD from the saved display buffer. |
| [$4873](calls/48.md#s4873) | [04:6251](rom.md#p046251) | `_FNDDB` | Return | Search the graph database for an equation. |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | `_AllEq` | Return | Scan the graph equations. |
| [$4879](calls/48.md#s4879) | [04:6263](rom.md#p046263) | `_fndallseleq` | Return | Find the equations selected for graphing. |
| [$487C](calls/48.md#s487C) | [04:63D4](rom.md#p0463D4) | `_NEXTEQ` | Return | Find the next graph equation. |
| [$487F](calls/48.md#s487F) | [04:63D8](rom.md#p0463D8) | `_PREVEQ` | Return | Find the previous graph equation. |
| [$4882](calls/48.md#s4882) | [04:6490](rom.md#p046490) | `_BLINKGCUR` | Return | Update the blinking graph cursor. |
| [$4885](calls/48.md#s4885) | [04:64B9](rom.md#p0464B9) | `_NBCURSOR` | Return | Manage the nonblinking graph cursor. |
| [$4888](calls/48.md#s4888) | [04:65E2](rom.md#p0465E2) | `_STATMARK` | Return | Select the mark used to draw a statistical data point. |
| [$488B](calls/48.md#s488B) | [04:6683](rom.md#p046683) | `_CHKTEXTCURS` | Return | Check the graph text cursor state. |
| [$488E](calls/48.md#s488E) | [04:678B](rom.md#p04678B) | `_Regraph` | Return | Redraw the graph using the current graph settings. |
| [$4891](calls/48.md#s4891) | [04:69D3](rom.md#p0469D3) | `_DOREFFLAGS02` | Return | Mark graph-window values for recalculation. |
| [$4894](calls/48.md#s4894) | [04:717D](rom.md#p04717D) | `INITNSEQ` | Return | Initialize the sequence index when the sequence flag permits it. |
| [$4897](calls/48.md#s4897) | [04:71A7](rom.md#p0471A7) | `_YRES` | Return | Process a graph point at the current graph resolution. |
| [$489A](calls/48.md#s489A) | [04:756B](rom.md#p04756B) | `_Ceiling` | Return | Round a real up to the smallest integer at least as large. |
| [$489D](calls/48.md#s489D) | [04:7671](rom.md#p047671) | `PutXY` | Return | Display the X and Y coordinate values. |
| [$48A0](calls/48.md#s48A0) | [04:7821](rom.md#p047821) | `_PUTEQUNO` | Return | Display an equation number for the current graph mode. |
| [$48A3](calls/48.md#s48A3) | [04:7AD5](rom.md#p047AD5) | `_PDspGrph` | Return | Copy the saved graph image onto the display. |
| [$48A6](calls/48.md#s48A6) | [04:7B0F](rom.md#p047B0F) | `_HorizCmd` | Return | Draw a horizontal graph line. |
| [$48A9](calls/48.md#s48A9) | [04:7B26](rom.md#p047B26) | `_VertCmd` | Return | Draw a vertical graph line. |
| [$48AC](calls/48.md#s48AC) | [04:7B3B](rom.md#p047B3B) | `_LineCmd` | Return | Process a command to draw a line between two points. |
| [$48AF](calls/48.md#s48AF) | [04:7B4D](rom.md#p047B4D) | `_UnLineCmd` | Return | Erase a line between two points. |
| [$48B2](calls/48.md#s48B2) | [04:7B83](rom.md#p047B83) | `_PointCmd` | Return | Process a point drawing command. |
| [$48B5](calls/48.md#s48B5) | [04:7BB8](rom.md#p047BB8) | `_PixelTest` | Return | Read the current state of a pixel. |
| [$48B8](calls/48.md#s48B8) | [04:7BBD](rom.md#p047BBD) | `_PixelCmd` | Return | Set, erase or invert a pixel according to the requested operation. |
| [$48BB](calls/48.md#s48BB) | [04:7C14](rom.md#p047C14) | `_TanLnF` | Return | The equation name on FPS supplies the slope. X and OP1 supply the point. Changing OP1 from 1 to 4 moved the plotted line while X and the equation stayed fixed. See the graph tests. |
| [$48BE](calls/48.md#s48BE) | [04:7D37](rom.md#p047D37) | `_DRAWCMD_INIT` | Return | Initialize drawing flags, workspace and the starting X coordinate. |
| [$48C1](calls/48.md#s48C1) | [04:7D5C](rom.md#p047D5C) | `_DrawCmd` | Return | Evaluate the supplied function across the graph window and plot its values. |
| [$48C4](calls/48.md#s48C4) | [04:7DB9](rom.md#p047DB9) | `_SHADECMD` | Return | Shade the region between two functions over the specified interval. |
| [$48C7](calls/48.md#s48C7) | [04:7F36](rom.md#p047F36) | `_InvCmd` | Return | Begin drawing the inverse of a function. The interruption path is tested. |
| [$48CA](calls/48.md#s48CA) | [07:713A](rom.md#p07713A) | `_STATSHADE` | Return | Prepare statistical shading. The tested interruption occurs before drawing. |
| [$48CD](calls/48.md#s48CD) | [05:456A](rom.md#p05456A) | `_dspmattable` | Return | Display a matrix in the table editor. |
| [$48D0](calls/48.md#s48D0) | [05:5285](rom.md#p055285) | `_dsplsts` | Return | Display the list columns in the statistical editor. |
| [$48D3](calls/48.md#s48D3) | [05:5687](rom.md#p055687) | `_CloseEditBuf` | Return | Close the edit buffer and return its unused gap to available RAM. |
| [$48D6](calls/48.md#s48D6) | [05:58C6](rom.md#p0558C6) | `_parseEditBuf` | Return | Closes the edit context and evaluates the equation named @. Real expressions were returned in OP1. A missing @ triggers $8D. The final type check can also transfer to an error path. |
| [$48D9](calls/48.md#s48D9) | [05:5AFB](rom.md#p055AFB) | `PutSM` | Return | Copy a message into the text shadow for display. |
| [$48DC](calls/48.md#s48DC) | [05:5B77](rom.md#p055B77) | `_DspCurTbl` | Return | Display the current table with the selected cursor position. |
| [$48DF](calls/48.md#s48DF) | [05:5BB1](rom.md#p055BB1) | `_DSPGRTBL` | Return | Prepare the graph table and its screen offsets. |
| [$48E2](calls/48.md#s48E2) | [05:5C3C](rom.md#p055C3C) | `_zeroTemplate` | Return | Clear the thirteen-byte table template. |
| [$48E5](calls/48.md#s48E5) | [05:6214](rom.md#p056214) | `_settblrefs` | Return | Mark table references for reevaluation. |
| [$48E8](calls/48.md#s48E8) | [05:6368](rom.md#p056368) | `_dispTblBot` | Return | Draw the bottom line of the table for the selected equation. |
| [$48EB](calls/48.md#s48EB) | [05:64A5](rom.md#p0564A5) | `_DispTblTop` | Return | Draw the table header with its independent variable. |
| [$48EE](calls/48.md#s48EE) | [05:66EA](rom.md#p0566EA) | `_dispTblbody` | Return | Display table cells and restore the working pointers. |
| [$48F1](calls/48.md#s48F1) | [05:6BA7](rom.md#p056BA7) | `_VPUTBLANK` | Return | Advance the small-font pen by a blank space. |
| [$48F4](calls/48.md#s48F4) | [05:6E39](rom.md#p056E39) | `_TBLTRACE` | Return | Prepare the selected plot for table tracing. |
| [$48F7](calls/48.md#s48F7) | [05:70A9](rom.md#p0570A9) | `_dispListNameY` | Return | Display the list name selected by the byte at HL. |
| [$48FA](calls/48.md#s48FA) | [05:7403](rom.md#p057403) | `_CurNameLength` | Return | Measure the current variable name up to the name limit. |
| [$48FD](calls/48.md#s48FD) | [05:7482](rom.md#p057482) | `_NameToBuf` | Return | Convert a list identifier or text name to buffer form. |

<a id="q49"></a>
## $49xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4900](calls/49.md#s4900) | [06:487F](rom.md#p06487F) | `_jpromptcursor` | Return | Position the cursor for a prompt. |
| [$4903](calls/49.md#s4903) | [06:4344](rom.md#p064344) | `_BufLeft` | Return | Move the edit gap left across one token. |
| [$4906](calls/49.md#s4906) | [06:4378](rom.md#p064378) | `_BufRight` | Return | Move the edit gap right across one token. |
| [$4909](calls/49.md#s4909) | [06:43A1](rom.md#p0643A1) | `_bufInsert` | Return | Insert a token at the edit position. |
| [$490C](calls/49.md#s490C) | [06:43BE](rom.md#p0643BE) | `_bufQueueChar` | Return | Append a character to the editor’s queue. |
| [$490F](calls/49.md#s490F) | [06:43F4](rom.md#p0643F4) | `_BufReplace` | Return | Replace the token at the cursor. |
| [$4912](calls/49.md#s4912) | [06:4443](rom.md#p064443) | `_BufDelete` | Return | Delete the next token by advancing the start of the text after the gap. |
| [$4915](calls/49.md#s4915) | [06:445C](rom.md#p06445C) | `_BUFPEEK` | Return | Read a token into DE without deleting it. |
| [$4918](calls/49.md#s4918) | [06:445F](rom.md#p06445F) | `_BUFPEEK1` | Return | Decode a token into DE on the first alternate entry path. |
| [$491B](calls/49.md#s491B) | [06:4463](rom.md#p064463) | `_BUFPEEK2` | Return | Read the token at the supplied position into DE. |
| [$491E](calls/49.md#s491E) | [06:4467](rom.md#p064467) | `_BUFPEEK3` | Return | Complete a token read and indicate a two-byte token in carry. |
| [$4921](calls/49.md#s4921) | [06:4477](rom.md#p064477) | `_BufToBtm` | Return | Move the editing position to the end of the buffer. |
| [$4924](calls/49.md#s4924) | [06:4492](rom.md#p064492) | `_setupEditEqu` | Return | Open an equation for editing. |
| [$4927](calls/49.md#s4927) | [06:449C](rom.md#p06449C) | `_BufToTop` | Return | Move the editing position to the beginning of the buffer. |
| [$492A](calls/49.md#s492A) | [06:44BE](rom.md#p0644BE) | `_isEditFull` | Return | Test whether the edit gap is full. |
| [$492D](calls/49.md#s492D) | [00:1982](rom.md#p001982) | `_IsEditEmpty` | Return | Test whether the edit buffer contains any text. |
| [$4930](calls/49.md#s4930) | [00:1986](rom.md#p001986) | `_IsAtTop` | Return | Check whether the cursor is at the beginning of the edit buffer. |
| [$4933](calls/49.md#s4933) | [00:198F](rom.md#p00198F) | `_IsAtBtm` | Return | Check whether the cursor is at the end of the edit buffer. |
| [$4936](calls/49.md#s4936) | [06:44C8](rom.md#p0644C8) | `_BufClear` | Return | Make the edit buffer empty by expanding its gap to the whole buffer. |
| [$4939](calls/49.md#s4939) | [06:44D5](rom.md#p0644D5) | `_JcursorFirst` | Return | Move to the first editing position and update the display. |
| [$493C](calls/49.md#s493C) | [06:44EB](rom.md#p0644EB) | `_JcursorLast` | Return | Move to the last editing position and update the display. |
| [$493F](calls/49.md#s493F) | [06:44FD](rom.md#p0644FD) | `_CursorLeft` | Return | Move the text cursor left one editing position. |
| [$4942](calls/49.md#s4942) | [06:453B](rom.md#p06453B) | `_cursorRight` | Return | Move the text cursor right one editing position. |
| [$4945](calls/49.md#s4945) | [06:45A8](rom.md#p0645A8) | `_cursorUp` | Return | Move the text cursor to the line above. |
| [$4948](calls/49.md#s4948) | [06:45F4](rom.md#p0645F4) | `_CursorDown` | Return | Move the text cursor to the line below. |
| [$494B](calls/49.md#s494B) | [06:4656](rom.md#p064656) | `_cursorToOffset` | Return | Move the cursor to a specified offset in the text. |
| [$494E](calls/49.md#s494E) | [06:4671](rom.md#p064671) | `_InsDisp` | Return | Insert a token and display the changed text. |
| [$4951](calls/49.md#s4951) | [06:46DE](rom.md#p0646DE) | `_FDISPBOL1` | Return | Redraw text from the beginning of the line on the alternate path. |
| [$4954](calls/49.md#s4954) | [06:46FC](rom.md#p0646FC) | `_FDISPBOL` | Return | Redraw the current edit line from its beginning. |
| [$4957](calls/49.md#s4957) | [06:4795](rom.md#p064795) | `DispEOW` | Return | Display the remainder of the editing window. |
| [$495A](calls/49.md#s495A) | [06:47D1](rom.md#p0647D1) | `DispHead` | Return | Display the text before the edit gap. |
| [$495D](calls/49.md#s495D) | [06:47DA](rom.md#p0647DA) | `DispTail` | Return | Display the text after the edit gap. |
| [$4960](calls/49.md#s4960) | [06:47E3](rom.md#p0647E3) | `_PutTokString` | Return | Display the characters represented by calculator tokens. |
| [$4963](calls/49.md#s4963) | [06:47F4](rom.md#p0647F4) | `_setupEditCmd` | Return | Set up the command-line edit buffer. |
| [$4966](calls/49.md#s4966) | [06:4825](rom.md#p064825) | `_setEmptyEditEqu` | Return | Set up an empty equation for editing. |
| [$4969](calls/49.md#s4969) | [06:4826](rom.md#p064826) | `_SetEmptyEditPtr` | Return | Initialize the buffer pointers for an empty field. |
| [$496C](calls/49.md#s496C) | [06:4844](rom.md#p064844) | `_CloseEditEqu` | Return | Close an equation and commit its edited tokens. |
| [$496F](calls/49.md#s496F) | [06:4871](rom.md#p064871) | `_GetPrevTok` | Return | Read the preceding calculator token. |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | `_GetKey` | Return | Wait for and return a processed key code in A. |
| [$4975](calls/49.md#s4975) | [06:4CA0](rom.md#p064CA0) | `_canIndic` | Return | Cancel the active display indicator. |
| [$4978](calls/49.md#s4978) | [06:4D0E](rom.md#p064D0E) | `_LCD_DRIVERON` | Return | Turn on the LCD driver using the saved display setting. |
| [$497B](calls/49.md#s497B) | [06:4D7B](rom.md#p064D7B) | `_DFMIN2` | Return | Minimize an expression over an interval and return the estimated minimizing argument in OP1. |
| [$497E](calls/49.md#s497E) | [06:50E5](rom.md#p0650E5) | `FormDisp` | Return | Convert the number in OP1 to a display string. |
| [$4981](calls/49.md#s4981) | [06:52C2](rom.md#p0652C2) | `_formMatrix` | Return | Update matrix formatting and the selected element position. |
| [$4984](calls/49.md#s4984) | [06:52E1](rom.md#p0652E1) | `_wscrollLeft` | Return | Scroll the formatted view left if scrolling is enabled. |
| [$4987](calls/49.md#s4987) | [06:52EF](rom.md#p0652EF) | `_wscrollUp` | Return | Scroll the formatted view up if scrolling is enabled. |
| [$498A](calls/49.md#s498A) | [06:52FD](rom.md#p0652FD) | `_wscrollDown` | Return | Scroll the formatted view down if scrolling is enabled. |
| [$498D](calls/49.md#s498D) | [06:530B](rom.md#p06530B) | `_wscrollRight` | Return | Scroll the formatted view right if scrolling is enabled. |
| [$4990](calls/49.md#s4990) | [06:5572](rom.md#p065572) | `_FormEReal` | Return | Format a real number into display characters. |
| [$4993](calls/49.md#s4993) | [06:558E](rom.md#p06558E) | `_formERealTOK` | Return | Format a real number as calculator tokens for editing. |
| [$4996](calls/49.md#s4996) | [06:57EE](rom.md#p0657EE) | `_FormDCplx` | Return | Format both components of a complex number for display. |
| [$4999](calls/49.md#s4999) | [06:58EA](rom.md#p0658EA) | `_FormReal` | Return | Format a real value from OP1 into OP3 for a specified width. |
| [$499C](calls/49.md#s499C) | [06:5BC2](rom.md#p065BC2) | `_formScrollUp` | Return | Update the numeric formatting state for an upward scroll. |
| [$499F](calls/49.md#s499F) | [06:5C88](rom.md#p065C88) | `_setwinabove` | Return | Set the vertical offset of the window above the current position. |
| [$49A2](calls/49.md#s49A2) | [06:5D04](rom.md#p065D04) | `_disarmScroll` | Return | Disable scrolling and reset its flags. |
| [$49A5](calls/49.md#s49A5) | [06:5D29](rom.md#p065D29) | `OP1toEdit` | Return | Replace the edit buffer with decimal tokens representing OP1. |
| [$49A8](calls/49.md#s49A8) | [06:5D61](rom.md#p065D61) | `_MinToEdit` | Return | Write the two interval endpoints into the edit buffer as a list. |
| [$49AB](calls/49.md#s49AB) | [06:5DB4](rom.md#p065DB4) | `_rclVarToEdit` | Return | Recall the named variable’s tokens into the edit buffer. |
| [$49AE](calls/49.md#s49AE) | [06:5DB7](rom.md#p065DB7) | `_rclVarToEditPtR` | Return | Replace the edit text with the variable data addressed by DE. |
| [$49B1](calls/49.md#s49B1) | [06:5DD0](rom.md#p065DD0) | `_RCLENTRYTOEDIT` | Return | Replace the edit text with an entry addressed by HL. |
| [$49B4](calls/49.md#s49B4) | [06:5DEE](rom.md#p065DEE) | `_rclToQueue` | Return | Append recalled tokens to the edit queue. |
| [$49B7](calls/49.md#s49B7) | [06:5F49](rom.md#p065F49) | `_FORMTOTOK` | Return | Convert formatted punctuation into calculator tokens. |
| [$49BA](calls/49.md#s49BA) | [06:5F9D](rom.md#p065F9D) | `_DISP_INTERVAL` | Return | Display two real numbers as an interval. |
| [$49BD](calls/49.md#s49BD) | [06:5FCA](rom.md#p065FCA) | `_DisplstName` | Return | Display a list name. |
| [$49C0](calls/49.md#s49C0) | [06:5FFF](rom.md#p065FFF) | `_dispSLstNameHL` | Return | Prepare a custom list name from HL for display. |
| [$49C3](calls/49.md#s49C3) | [06:6F50](rom.md#p066F50) | `_EditEqu` | Return | Open the selected equation field for editing. |
| [$49C6](calls/49.md#s49C6) | [06:6F7A](rom.md#p066F7A) | `_closeEquField` | Return | Commit the field and close its editor. |
| [$49C9](calls/49.md#s49C9) | [06:6F81](rom.md#p066F81) | `_AutoSelect` | Return | Select the equation for graphing after editing. |
| [$49CC](calls/49.md#s49CC) | [06:7122](rom.md#p067122) | `_DISPYEOS` | Return | Clear the text shadow from the cursor through the end of the screen. |
| [$49CF](calls/49.md#s49CF) | [06:7191](rom.md#p067191) | `_dispNumEOS` | Return | Clear the text shadow from the next row through the end of the screen. |
| [$49D2](calls/49.md#s49D2) | [06:71EC](rom.md#p0671EC) | `GetEndVar` | Return | Find the first token and the address just past the variable’s data. |
| [$49D5](calls/49.md#s49D5) | [06:71FC](rom.md#p0671FC) | `DispForward` | Return | Display tokens forward from DE to the exclusive end in HL. |
| [$49D8](calls/49.md#s49D8) | [06:72A7](rom.md#p0672A7) | `_DispYPrompt2` | Return | Print an equation prompt such as Y₁=. |
| [$49DB](calls/49.md#s49DB) | [06:72E3](rom.md#p0672E3) | `_stringwidth` | Return | Measure the display width of a token sequence. |
| [$49DE](calls/49.md#s49DE) | [07:6EB8](rom.md#p076EB8) | `DispErrorScreen` | Return | Display the calculator’s error message for the error number. |
| [$49E1](calls/49.md#s49E1) | [07:710D](rom.md#p07710D) | `_POPCX` | Return | Restore the previous application context. |
| [$49E4](calls/49.md#s49E4) | [07:7133](rom.md#p077133) | `_loadnoeentry` | Return | Install the default error entry point. |
| [$49E7](calls/49.md#s49E7) | [06:7481](rom.md#p067481) | `_SaveScreen` | Return | Save the screen flags for a later context change. |
| [$49EA](calls/49.md#s49EA) | [06:7499](rom.md#p067499) | `_RETSCREEN` | Return | Restore the saved screen flags. |
| [$49ED](calls/49.md#s49ED) | [06:74C3](rom.md#p0674C3) | `_RetScreenErr` | Return | Restore the screen flags on the error path. |
| [$49F0](calls/49.md#s49F0) | [00:183A](rom.md#p00183A) | `_CheckSplitFlag` | Return | Check whether split-screen mode is active and not overridden. |
| [$49F3](calls/49.md#s49F3) | [06:762A](rom.md#p06762A) | `_SolveRedisp` | Return | Redraw the solver choices and restore the cursor. |
| [$49F6](calls/49.md#s49F6) | [06:763C](rom.md#p06763C) | `_SolveDisp` | Return | Draw the solver choices on the bottom row. |
| [$49F9](calls/49.md#s49F9) | [06:77E7](rom.md#p0677E7) | `_itemName` | Return | Find the name of a selected mode item. |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | `_SetNorm_Vals` | Return | Set the display layout for a full-height screen. |
| [$49FF](calls/49.md#s49FF) | [06:7E5E](rom.md#p067E5E) | `SetYOffset` | Return | Set vertical offsets and limits for the reduced display. |

<a id="q4A"></a>
## $4Axx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4A02](calls/4A.md#s4A02) | [07:4474](rom.md#p074474) | `ConvKeyToTok` | Return | Translate a key code into a calculator token, consulting keyExtend for extended keys. |
| [$4A05](calls/4A.md#s4A05) | [07:44AF](rom.md#p0744AF) | `KeyFCIndexToToken` | Return | The $FC branch of $4A02 fetches keyExtend into A and falls through here. Direct callers supply A. DE receives the two bytes at 07:422C + 2×A in big-endian order. HL points at the second byte. |
| [$4A08](calls/4A.md#s4A08) | [07:44B7](rom.md#p0744B7) | `KeyFEIndexToToken` | Return | The $FE branch of $4A02 enters here with A=keyExtend. Below $69, E comes from 07:4099+A and D is zero. Otherwise subtract $69 and index two-byte big-endian entries at 07:4102. No upper-bound check is visible. |
| [$4A0B](calls/4A.md#s4A0B) | [07:44CF](rom.md#p0744CF) | `TokToKey` | Return | Translate a calculator token to a key code. |
| [$4A0E](calls/4A.md#s4A0E) | [1C:4068](rom.md#p1C4068) | `SendSkipExitPacket` | Return | Send a skip or exit packet with the supplied reason. |
| [$4A11](calls/4A.md#s4A11) | [1C:4EC9](rom.md#p1C4EC9) | `GetVarCmd` | Return | Request a named variable from a connected device. |
| [$4A14](calls/4A.md#s4A14) | [1C:4F9D](rom.md#p1C4F9D) | `_SendVarCmd` | Return | Respond to a variable request from another device. |
| [$4A17](calls/4A.md#s4A17) | [1C:4FC3](rom.md#p1C4FC3) | `SendScreenshot` | Return | Negotiate a screenshot transfer and send the display data. |
| [$4A1A](calls/4A.md#s4A1A) | [1C:500B](rom.md#p1C500B) | `keyscnlnk` | Return | Poll the link lines while scanning for key activity. |
| [$4A1D](calls/4A.md#s4A1D) | [1C:5A9F](rom.md#p1C5A9F) | `DeselectAllVars` | Return | Clear the selection bits on variables in the Symbol Table. |
| [$4A20](calls/4A.md#s4A20) | [07:7625](rom.md#p077625) | `_DelRes` | Return | Remove the reserved object used by the current operation. |
| [$4A23](calls/4A.md#s4A23) | [07:4D7C](rom.md#p074D7C) | `_ConvLcToLr` | Return | Convert a complex list to a real list. |
| [$4A26](calls/4A.md#s4A26) | [07:4DB8](rom.md#p074DB8) | `_RedimMat` | Return | Resize a matrix while retaining the overlapping cells. Removed cells return nine bytes each to available RAM. |
| [$4A29](calls/4A.md#s4A29) | [07:4F6B](rom.md#p074F6B) | `_IncLstSize` | Return | Increase the number of elements in a list. |
| [$4A2C](calls/4A.md#s4A2C) | [07:4F7E](rom.md#p074F7E) | `_InsertList` | Return | Make room for an element at a selected list position. |
| [$4A2F](calls/4A.md#s4A2F) | [07:4FBA](rom.md#p074FBA) | `_DelListEl` | Return | Remove one list element and close the gap. |
| [$4A32](calls/4A.md#s4A32) | [07:4FE2](rom.md#p074FE2) | `_EditProg` | Return | Open a program in the editor. |
| [$4A35](calls/4A.md#s4A35) | [07:5027](rom.md#p075027) | `_CloseProg` | Return | Close the program editor and save the text. |
| [$4A38](calls/4A.md#s4A38) | [07:504B](rom.md#p07504B) | `_ClrGraphRef` | Return | Clear the graph reference state. |
| [$4A3B](calls/4A.md#s4A3B) | [07:505F](rom.md#p07505F) | `_FixTempCnt` | Return | Correct the temporary-object count. |
| [$4A3E](calls/4A.md#s4A3E) | [07:5092](rom.md#p075092) | `_SAVEDATA` | Return | Save a copy of the named data before editing. |
| [$4A41](calls/4A.md#s4A41) | [07:50F3](rom.md#p0750F3) | `_RESTOREDATA` | Return | Restore previously saved variable data if a copy exists. |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | `_FindAlphaUp` | Return | Search the Symbol Table in ascending name order. |
| [$4A47](calls/4A.md#s4A47) | [07:512B](rom.md#p07512B) | `_FindAlphaDn` | Return | Search the Symbol Table in descending name order. |
| [$4A4A](calls/4A.md#s4A4A) | [07:5231](rom.md#p075231) | `_CmpSyms` | Return | Compare two equal-length symbol names from their last bytes. `ABC` and `ABB` are example strings. The first subtraction borrows, so even the two equal pairs fail the zero test. Use C equal to the original length to detect equality. See the byte-by-byte example. |
| [$4A4D](calls/4A.md#s4A4D) | [07:52DA](rom.md#p0752DA) | `_CREATETEMP` | Return | Create a temporary object for an intermediate result. |
| [$4A50](calls/4A.md#s4A50) | [07:534B](rom.md#p07534B) | `_CleanAll` | Return | Remove temporary objects and make their RAM reusable. |
| [$4A53](calls/4A.md#s4A53) | [07:53C8](rom.md#p0753C8) | `MoveToNextSym` | Return | Advance to the next entry in the variable-length Symbol Table. |
| [$4A56](calls/4A.md#s4A56) | [07:53E4](rom.md#p0753E4) | `_ConvLrToLc` | Return | Expand each real list element to a complex value with zero imaginary part. |
| [$4A59](calls/4A.md#s4A59) | [07:545B](rom.md#p07545B) | `_TblScreenDn` | Return | Scroll the table display down. |
| [$4A5C](calls/4A.md#s4A5C) | [07:546C](rom.md#p07546C) | `_TblScreenUp` | Return | Scroll the table display up. |
| [$4A5F](calls/4A.md#s4A5F) | [07:5491](rom.md#p075491) | `_SCREENUP` | Return | Scroll the screen contents upward. |
| [$4A62](calls/4A.md#s4A62) | [07:54BD](rom.md#p0754BD) | `_ScreenUpDown` | Return | Move rows in the requested vertical direction. |
| [$4A65](calls/4A.md#s4A65) | [07:598E](rom.md#p07598E) | `ZIfRclHandler` | Return | Test whether the recall handler is active. |
| [$4A68](calls/4A.md#s4A68) | [07:5998](rom.md#p075998) | `ZIfRclkApp` | Return | Test the recall key’s application context. |
| [$4A6B](calls/4A.md#s4A6B) | [07:5BD7](rom.md#p075BD7) | `RclKey` | Return | Open the recall prompt at the bottom of the screen. |
| [$4A6E](calls/4A.md#s4A6E) | [07:5BDB](rom.md#p075BDB) | `_RCLREGEQ_CALL` | Return | Enter the regression equation recall path. |
| [$4A71](calls/4A.md#s4A71) | [07:5C80](rom.md#p075C80) | `RclRegEq` | Return | Recall the saved regression equation. |
| [$4A74](calls/4A.md#s4A74) | [07:5C80](rom.md#p075C80) | `_initNamePrompt` | Return | Initialize the prompt for a variable name. |
| [$4A77](calls/4A.md#s4A77) | [07:5D13](rom.md#p075D13) | `_NamePrompt2` | Return | Continue accepting a name in the prompt. |
| [$4A7A](calls/4A.md#s4A7A) | [07:5D16](rom.md#p075D16) | `_CATALOGCHK` | Return | Check the current catalog selection. |
| [$4A7D](calls/4A.md#s4A7D) | [07:5D4E](rom.md#p075D4E) | `CatalogChk` | Return | Check the catalog state on the alternate entry path. |
| [$4A80](calls/4A.md#s4A80) | [07:60CF](rom.md#p0760CF) | `_QUAD` | Return | Finish a line of text, wrapping at the last column on the observed path. |
| [$4A83](calls/4A.md#s4A83) | [07:67C7](rom.md#p0767C7) | `_GRAPHQUAD` | Return | Numerically integrate the supplied expression between the two bounds and put the result in OP1. |
| [$4A86](calls/4A.md#s4A86) | [07:6C23](rom.md#p076C23) | `_BC2NOREAL` | Return | Calls $4A83 directly at 07:6C44. With Y₁=X−2, X=3 and b on top of the stack, OP1 agrees with the signed integral from b to 3 for b=2 and b=4. The first stack slot survives. The graph loop changes X. |
| [$4A89](calls/4A.md#s4A89) | [18:429E](rom.md#p18429E) | `RequireTwoRealStackValues` | Return | Sets B=2 and falls into $4A8C. Starting at FPS−9, checks the low five bits of each nine-byte object tag, walking downward. A nonzero type takes error $89. FPS is unchanged. |
| [$4A8C](calls/4A.md#s4A8C) | [18:42A0](rom.md#p1842A0) | `_ErrNonReal` | Return | Check a sequence of floating-point operands for a non-real value. |
| [$4A8F](calls/4A.md#s4A8F) | [18:50B3](rom.md#p1850B3) | `DisplayEquSmall` | Return | Display equation tokens in the small font. |
| [$4A92](calls/4A.md#s4A92) | [18:5883](rom.md#p185883) | `_FORSEQINIT` | Return | Initialize the sequence evaluation state. |
| [$4A95](calls/4A.md#s4A95) | [18:58A2](rom.md#p1858A2) | `_GRPHPARS` | Return | Evaluate a graph equation with a saved parser context. |
| [$4A98](calls/4A.md#s4A98) | [18:58A8](rom.md#p1858A8) | `_PLOTPARS` | Return | Evaluate a plot expression. |
| [$4A9B](calls/4A.md#s4A9B) | [18:5932](rom.md#p185932) | `_ParseInp` | Return | Parse the input expression and return its value in OP1. |
| [$4A9E](calls/4A.md#s4A9E) | [18:593D](rom.md#p18593D) | `_PARSEOFF` | Return | Set the parser’s position relative to the expression start. |
| [$4AA1](calls/4A.md#s4AA1) | [18:5A7A](rom.md#p185A7A) | `_PARSESCAN` | Return | Scan through the current equation and restore the stacks. |
| [$4AA4](calls/4A.md#s4AA4) | [18:5A83](rom.md#p185A83) | `_GETPARSE` | Return | Restore a saved expression and its position from the two OS stacks. |
| [$4AA7](calls/4A.md#s4AA7) | [18:5AB3](rom.md#p185AB3) | `_SAVEPARSE` | Return | Save the nine-byte source name on the Floating Point Stack and the cursor offset on the Operator Stack. |
| [$4AAA](calls/4A.md#s4AAA) | [18:5B08](rom.md#p185B08) | `_InitPFlgs` | Return | Reset parser status flags before evaluation. |
| [$4AAD](calls/4A.md#s4AAD) | [18:5BE1](rom.md#p185BE1) | `_CKENDLINERR` | Return | Check for an unexpected end of the input line. |
| [$4AB0](calls/4A.md#s4AB0) | [18:5CAB](rom.md#p185CAB) | `_OP2Set60` | Return | Put the number 60 in OP2 in TI floating-point format. |
| [$4AB3](calls/4A.md#s4AB3) | [18:6039](rom.md#p186039) | `_GETSTATPTR` | Return | Find the address of a statistics result. |
| [$4AB6](calls/4A.md#s4AB6) | [18:603F](rom.md#p18603F) | `_CMP_STATPTR` | Return | Compare the current pointer with the statistics data location. |
| [$4AB9](calls/4A.md#s4AB9) | [18:604D](rom.md#p18604D) | `_VARSYSADR` | Return | Resolve a system variable to its address. |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | `_StoSysTok` | Return | Store a value in the system variable selected by its token. |
| [$4ABF](calls/4A.md#s4ABF) | [18:60FF](rom.md#p1860FF) | `_StoAns` | Return | Store the current result as Ans. |
| [$4AC2](calls/4A.md#s4AC2) | [18:610F](rom.md#p18610F) | `_StoTheta` | Return | Store the value in θ. |
| [$4AC5](calls/4A.md#s4AC5) | [18:6117](rom.md#p186117) | `_StoR` | Return | Store the value in R. |
| [$4AC8](calls/4A.md#s4AC8) | [18:611F](rom.md#p18611F) | `_StoY` | Return | Store the value in Y. |
| [$4ACB](calls/4A.md#s4ACB) | [18:6127](rom.md#p186127) | `_StoN` | Return | Store the value in n. |
| [$4ACE](calls/4A.md#s4ACE) | [18:614F](rom.md#p18614F) | `_StoT` | Return | Store the value in T. |
| [$4AD1](calls/4A.md#s4AD1) | [18:6157](rom.md#p186157) | `_StoX` | Return | Store the value in X. |
| [$4AD4](calls/4A.md#s4AD4) | [18:615D](rom.md#p18615D) | `_StoOther` | Return | Store the value in the selected variable. |
| [$4AD7](calls/4A.md#s4AD7) | [18:6635](rom.md#p186635) | `_RclAns` | Return | Recall the last result Ans. |
| [$4ADA](calls/4A.md#s4ADA) | [18:663A](rom.md#p18663A) | `_RclY` | Return | Recall Y. |
| [$4ADD](calls/4A.md#s4ADD) | [18:663F](rom.md#p18663F) | `_RclN` | Return | Recall n. |
| [$4AE0](calls/4A.md#s4AE0) | [18:6644](rom.md#p186644) | `_RclX` | Return | Recall X. |
| [$4AE3](calls/4A.md#s4AE3) | [18:6647](rom.md#p186647) | `_RclVarSym` | Return | Recall the value of the named symbol. |
| [$4AE6](calls/4A.md#s4AE6) | [18:66BF](rom.md#p1866BF) | `_RclSysTok` | Return | Read a system variable selected by its token. |
| [$4AE9](calls/4A.md#s4AE9) | [18:6B15](rom.md#p186B15) | `_StMatEl` | Return | Store the value in a matrix element. |
| [$4AEC](calls/4A.md#s4AEC) | [18:6B1E](rom.md#p186B1E) | `_STLSTVECEL` | Return | Store the value in a list or vector element. |
| [$4AEF](calls/4A.md#s4AEF) | [18:71F3](rom.md#p1871F3) | `_ConvOP1` | Return | Convert the operand in OP1 for storage. |
| [$4AF2](calls/4A.md#s4AF2) | [18:7522](rom.md#p187522) | `_Find_Parse_Formula` | Return | Find a formula attached to a list before evaluation. |
| [$4AF5](calls/4A.md#s4AF5) | [18:7525](rom.md#p187525) | `_PARSE_FORMULA` | Return | Evaluate a list’s attached formula if one exists. |
| [$4AF8](calls/4A.md#s4AF8) | [18:5CE7](rom.md#p185CE7) | `ScanExpressionSpan` | Return | Saves DE and the cursor at $965D. Repeatedly calls 18:725C and updates the cursor from BC, continuing on NC or token $11. With odd E and Y₁ as input, copies the token span into a length-prefixed temporary string and returns its name in OP1. A comma within the tested expression survived the copy. |
| [$4AFB](calls/4A.md#s4AFB) | [18:5DFC](rom.md#p185DFC) | `CheckParserLineEnd` | Return | Preserves HL and BC before calling the end-of-line predicate. Additional validation can branch to a syntax error. Used in the program-name parsing path. |
| [$4AFE](calls/4A.md#s4AFE) | [18:5E22](rom.md#p185E22) | `DispatchParserToken` | [Replay return](live.md#parser) | Process a name or Ans at the current position in an expression, then continue evaluation. This path handles assignment targets as well as values. TI-OS jumps here from the parser shared with $4AF8. A holds the current token, BC points to it and HL counts the following bytes in the captured expressions. For prgmABC, token $5F and the letters ABC become a type-5 program name in OP1. The expression and operator stacks determine what happens next. |

<a id="q4B"></a>
## $4Bxx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4B01](calls/4B.md#s4B01) | [18:5920](rom.md#p185920) | `InitializeThenParse` | Return | Calls $4AAA to reset parser flags, then falls into $4B04. Evaluating Y₁ respects multiplication precedence and restores the operand and floating-point stacks. |
| [$4B04](calls/4B.md#s4B04) | [18:5923](rom.md#p185923) | `ResumeFormulaParser` | Return | Evaluates the named Y₁ expression into OP1. On 2+3×4 the result is 14, $965D ends two bytes beyond the last token and the byte at $9305 survives. |
| [$4B07](calls/4B.md#s4B07) | [18:592F](rom.md#p18592F) | `EvaluateScratchProgram` | Return | Uses the program named # even with Y₁ in OP1. The tested program begins at $9DB3 with a two-byte length. Sets the parser bounds to its body, evaluates the expression into OP1 and clears $9305. |
| [$4B0A](calls/4B.md#s4B0A) | [18:6606](rom.md#p186606) | `ErrOnCertainDataTypes` | Return | Reject object types that cannot be used in the current expression. |
| [$4B0D](calls/4B.md#s4B0D) | [18:6618](rom.md#p186618) | `_CreatePair` | Return | Create the pair of values used by the parser. |
| [$4B10](calls/4B.md#s4B10) | [18:68C2](rom.md#p1868C2) | `_PUSHNUM` | Return | Push a numeric operand onto the Floating Point Stack and its operation code onto the Operator Stack. |
| [$4B13](calls/4B.md#s4B13) | [18:6F39](rom.md#p186F39) | `_INCCURPCERREND` | Return | Advance the parser cursor and check for premature end of input. |
| [$4B16](calls/4B.md#s4B16) | [18:6F3C](rom.md#p186F3C) | `_ERREND` | Return | Report an unexpected end of the expression. |
| [$4B19](calls/4B.md#s4B19) | [18:6F43](rom.md#p186F43) | `_COMMAERRF` | Return | Check for a comma between function arguments. |
| [$4B1C](calls/4B.md#s4B1C) | [18:6F46](rom.md#p186F46) | `_COMMAERR` | Return | Reject a missing argument separator. |
| [$4B1F](calls/4B.md#s4B1F) | [18:6F51](rom.md#p186F51) | `_STEQARG2` | Return | Store an equation argument as a temporary equation with its source location. |
| [$4B22](calls/4B.md#s4B22) | [18:6F57](rom.md#p186F57) | `_STEQARG` | Return | Save the current argument’s tokens for later evaluation. |
| [$4B25](calls/4B.md#s4B25) | [18:6F5A](rom.md#p186F5A) | `_INPARG` | Return | Collect the input argument as a temporary equation. |
| [$4B28](calls/4B.md#s4B28) | [18:6F5F](rom.md#p186F5F) | `_STEQARG3` | Return | Store the argument using the saved parser position. |
| [$4B2B](calls/4B.md#s4B2B) | [18:7014](rom.md#p187014) | `_NXTFETCH` | Return | Look ahead at the next byte without advancing the parser. |
| [$4B2E](calls/4B.md#s4B2E) | [18:7041](rom.md#p187041) | `_CKFETCHVAR` | Return | Read a variable name from the token stream. |
| [$4B31](calls/4B.md#s4B31) | [18:7044](rom.md#p187044) | `_FETCHVARA` | Return | Build a variable descriptor from the token in A. |
| [$4B34](calls/4B.md#s4B34) | [18:706C](rom.md#p18706C) | `_FETCHVAR` | Return | Decode the variable token in A into an operand name. |
| [$4B37](calls/4B.md#s4B37) | [18:708E](rom.md#p18708E) | `_CKENDLIN` | Return | Test for a line terminator. |
| [$4B3A](calls/4B.md#s4B3A) | [18:7091](rom.md#p187091) | `_CKENDEXP` | Return | Test for an expression terminator. |
| [$4B3D](calls/4B.md#s4B3D) | [18:7099](rom.md#p187099) | `_CKPARSEND` | Return | Check whether parsing has reached the end of the source. |
| [$4B40](calls/4B.md#s4B40) | [18:70A7](rom.md#p1870A7) | `_STOTYPEARG` | Return | Record the type of the current argument. |
| [$4B43](calls/4B.md#s4B43) | [18:71DF](rom.md#p1871DF) | `_ConvDim` | Return | Convert a dimension argument to an integer. |
| [$4B46](calls/4B.md#s4B46) | [18:71E2](rom.md#p1871E2) | `_ConvDim00` | Return | Convert the dimension on the alternate entry path. |
| [$4B49](calls/4B.md#s4B49) | [18:7258](rom.md#p187258) | `_AHEADEQUAL` | Return | Look ahead for an equals sign. |
| [$4B4C](calls/4B.md#s4B4C) | [18:725C](rom.md#p18725C) | `_PARSAHEADS` | Return | Scan ahead in the expression using the saved cursor. |
| [$4B4F](calls/4B.md#s4B4F) | [18:7260](rom.md#p187260) | `_PARSAHEAD` | Return | Look ahead in the expression. |
| [$4B52](calls/4B.md#s4B52) | [18:7395](rom.md#p187395) | `_AnsName` | Return | Build the name of the Ans variable. |
| [$4B55](calls/4B.md#s4B55) | [18:739E](rom.md#p18739E) | `_STOCMPREALS` | Return | Store the real components of the current numeric result. |
| [$4B58](calls/4B.md#s4B58) | [18:7486](rom.md#p187486) | `_GETDEPTR` | Return | Read the byte addressed by DE into A. |
| [$4B5B](calls/4B.md#s4B5B) | [18:7493](rom.md#p187493) | `_PUSH2BOPER` | Return | Push a two-byte operator on the Operator Stack. |
| [$4B5E](calls/4B.md#s4B5E) | [18:74A3](rom.md#p1874A3) | `_POP2BOPER` | Return | Pop a two-byte operator from the Operator Stack. |
| [$4B61](calls/4B.md#s4B61) | [18:74AC](rom.md#p1874AC) | `_PUSHOPER` | Return | Push an operator onto the Operator Stack. |
| [$4B64](calls/4B.md#s4B64) | [18:74BD](rom.md#p1874BD) | `_POPOPER` | Return | Pop an operator from the Operator Stack. |
| [$4B67](calls/4B.md#s4B67) | [00:2493](rom.md#p002493) | `_FIND_E_UNDEF` | Return | Look up the variable and raise an error if it is undefined. |
| [$4B6A](calls/4B.md#s4B6A) | [18:6F6C](rom.md#p186F6C) | `_STTMPEQ` | Return | Create a temporary equation containing the argument’s tokens and source offset. |
| [$4B6D](calls/4B.md#s4B6D) | [18:6FBB](rom.md#p186FBB) | `_FINDEOL` | Return | Find the end of the current line. |
| [$4B70](calls/4B.md#s4B70) | [18:6FFD](rom.md#p186FFD) | `_BRKINC` | Return | Check for a break while advancing the parser. |
| [$4B73](calls/4B.md#s4B73) | [18:7000](rom.md#p187000) | `IncFetch` | Return | Advance the parser and read the next byte. |
| [$4B76](calls/4B.md#s4B76) | [18:7007](rom.md#p187007) | `_CURFETCH` | Return | Read the current byte within the source bounds. |
| [$4B79](calls/4B.md#s4B79) | [19:4000](rom.md#p194000) | `_Random` | Return | Generate the next calculator pseudorandom value. |
| [$4B7C](calls/4B.md#s4B7C) | [19:403D](rom.md#p19403D) | `_StoRand` | Return | Store the random number generator state. |
| [$4B7F](calls/4B.md#s4B7F) | [19:40C1](rom.md#p1940C1) | `_RandInit` | Return | Initialize the random number generator. |
| [$4B82](calls/4B.md#s4B82) | [19:4126](rom.md#p194126) | `ResetStacks` | Return | Restore the floating-point, operator and error stack pointers to their bases. |
| [$4B85](calls/4B.md#s4B85) | [19:4139](rom.md#p194139) | `_Factorial` | Return | Calculate the factorial of the supplied number. |
| [$4B88](calls/4B.md#s4B88) | [02:7A58](rom.md#p027A58) | `_YONOFF` | Return | Change whether an equation is enabled for graphing. |
| [$4B8B](calls/4B.md#s4B8B) | [02:7B1C](rom.md#p027B1C) | `_EQSELUNSEL` | Return | Set or clear the graph-selection bit of the equation addressed by HL. |
| [$4B8E](calls/4B.md#s4B8E) | [19:466C](rom.md#p19466C) | `_ITSOLVER` | Return | Recalls X into OP6 and loads the window bounds from $8F50 and $8F59. Joins $4B91 at 19:4699. The tested stack holds the Y₁ name followed by the X name. A missing X produced $8D. |
| [$4B91](calls/4B.md#s4B91) | [19:467E](rom.md#p19467E) | `_GRITSOLVER` | Return | Reads two bounds from the floating-point stack. Saves the equation name from OP1 and constructs the X name before joining the window solver. The checked root lies strictly inside the supplied interval. |
| [$4B94](calls/4B.md#s4B94) | [19:46A5](rom.md#p1946A5) | `_ITSOLVERB` | Return | Solve an equation using explicit lower and upper bounds. |
| [$4B97](calls/4B.md#s4B97) | [19:46BC](rom.md#p1946BC) | `_ITSOLVERNB` | Return | Solve an equation using an initial guess without explicit bounds. |
| [$4B9A](calls/4B.md#s4B9A) | [1A:5D01](rom.md#p1A5D01) | `_ExTest_INT` | [Program result](live.md#programs) | Dispatch a statistical test by indexing a table of handler addresses with E. |
| [$4B9D](calls/4B.md#s4B9D) | [1A:5EE2](rom.md#p1A5EE2) | `DispatchByByteOffset` | [Program result](live.md#programs) | Select a statistical calculation by byte offset. TI-OS uses this entry for normal and Student’s t probability densities. Zero-extends A into DE, adds it to 1A:5EED, loads a little-endian destination through $0033 and jumps via HL. A is a byte offset. No doubling or bounds check occurs here. The first three words point to 1A:480F, 1A:43C6 and 1A:46CC. |
| [$4BA0](calls/4B.md#s4BA0) | [1A:42DB](rom.md#p1A42DB) | `_LogGamma` | Return | Calculate the base-ten logarithm of the gamma function. |
| [$4BA3](calls/4B.md#s4BA3) | [1A:6378](rom.md#p1A6378) | `_OneVar` | Return | Compute one-variable statistics for the supplied list. |
| [$4BA6](calls/4B.md#s4BA6) | [1A:7440](rom.md#p1A7440) | `_ONEVARS_0` | Return | Calculate the unweighted one-variable statistics result. |
| [$4BA9](calls/4B.md#s4BA9) | [1A:7542](rom.md#p1A7542) | `_ORDSTAT` | Return | Calculate order statistics from the list of observations. |
| [$4BAC](calls/4B.md#s4BAC) | [1A:7AD4](rom.md#p1A7AD4) | `_INITSTATANS2` | Return | Initialize the statistics result display and regression labels. |
| [$4BAF](calls/4B.md#s4BAF) | [1A:7E10](rom.md#p1A7E10) | `_ANOVA_SPEC` | Return | Display the Factor or Error row label in an analysis-of-variance table. |
| [$4BB2](calls/4B.md#s4BB2) | [03:4DCE](rom.md#p034DCE) | `_OutputExpr` | Return | Output the evaluated expression. |
| [$4BB5](calls/4B.md#s4BB5) | [04:44EB](rom.md#p0444EB) | `CentCursor` | Return | Center the graph cursor. |
| [$4BB8](calls/4B.md#s4BB8) | [04:475B](rom.md#p04475B) | `_TEXT` | Return | Draw text at the specified graph position and advance the pen. |
| [$4BBB](calls/4B.md#s4BBB) | [04:4A40](rom.md#p044A40) | `_FINISHSPEC` | Return | Finish a statistics display and clear its text shadow. |
| [$4BBE](calls/4B.md#s4BBE) | [04:5332](rom.md#p045332) | `_TRCYFUNC` | Return | Resume tracing a function with the saved graph position. |
| [$4BC1](calls/4B.md#s4BC1) | [04:569C](rom.md#p04569C) | `_RCL_SEQ_X` | Return | Recall the sequence X value selected by the sequence flags. |
| [$4BC4](calls/4B.md#s4BC4) | [04:5729](rom.md#p045729) | `_RCLSEQ2` | Return | Recall the sequence value selected by C. |
| [$4BC7](calls/4B.md#s4BC7) | [04:5CC8](rom.md#p045CC8) | `_GRPPutAway` | Return | Put away the graph context and clear the text shadow. |
| [$4BCA](calls/4B.md#s4BCA) | [04:5E2E](rom.md#p045E2E) | `_CKVALDELX` | Return | Check horizontal bounds before calculating the graph increment. |
| [$4BCD](calls/4B.md#s4BCD) | [04:5E34](rom.md#p045E34) | `_CKVALDELTA` | Return | Check the bounds used in a graph increment calculation. |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | `_GrBufClr` | Return | Erase the 768-byte graph image in RAM. |
| [$4BD3](calls/4B.md#s4BD3) | [04:6181](rom.md#p046181) | `_GRBUFCPY_V` | Return | Copy the graph image in RAM to the LCD. |
| [$4BD6](calls/4B.md#s4BD6) | [04:6267](rom.md#p046267) | `_FNDSELEQ` | Return | Locate an equation selected for graphing. |
| [$4BD9](calls/4B.md#s4BD9) | [04:66A1](rom.md#p0466A1) | `_CLRGRAPHXY` | Return | Clear the graph’s coordinate readout. |
| [$4BDC](calls/4B.md#s4BDC) | [04:6F87](rom.md#p046F87) | `_NEDXT_Y_STYLE` | Return | Advance to the next equation and load its drawing style. |
| [$4BDF](calls/4B.md#s4BDF) | [04:71BA](rom.md#p0471BA) | `_PLOTPT` | Return | Plot the point specified by OP1 and OP2. |
| [$4BE2](calls/4B.md#s4BE2) | [04:725F](rom.md#p04725F) | `_NEWINDEP` | Return | Replace the value at the current independent-variable pointer. |
| [$4BE5](calls/4B.md#s4BE5) | [04:7332](rom.md#p047332) | `DispAxes` | Return | Draw the graph axes. |
| [$4BE8](calls/4B.md#s4BE8) | [04:75E8](rom.md#p0475E8) | `_setPenX` | Return | Position the pen for the X readout. |
| [$4BEB](calls/4B.md#s4BEB) | [04:7604](rom.md#p047604) | `_setPenY` | Return | Position the pen for the Y readout. |
| [$4BEE](calls/4B.md#s4BEE) | [04:761B](rom.md#p04761B) | `_setPenT` | Return | Position the pen for the T readout. |
| [$4BF1](calls/4B.md#s4BF1) | [04:77FC](rom.md#p0477FC) | `_TAN_EQU_DISP` | Return | Display the equation of the tangent line. |
| [$4BF4](calls/4B.md#s4BF4) | [04:78A0](rom.md#p0478A0) | `_PutAns` | Return | Display the last answer. |
| [$4BF7](calls/4B.md#s4BF7) | [04:79A0](rom.md#p0479A0) | `_DispOP1A` | Return | Display the number in OP1 using the requested format. |
| [$4BFA](calls/4B.md#s4BFA) | [04:7C07](rom.md#p047C07) | `_MATHTANLN` | Return | The tested function-mode path gets the equation index from $8D1B and recalls Y before falling into $48BB at 04:7C14. A missing Y causes $8D. Other graph modes follow a different branch. |
| [$4BFD](calls/4B.md#s4BFD) | [04:7D94](rom.md#p047D94) | `_ENDDRAW` | Return | Finish the drawing operation and update display state. |

<a id="q4C"></a>
## $4Cxx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | `_SetTblGraphDraw` | Return | Request a graph redraw for the table display. |
| [$4C03](calls/4C.md#s4C03) | [1B:5396](rom.md#p1B5396) | `StartDialog` | [UI return](live.md#monitor) | Start a dialog with the default key handling and reset the selection. |
| [$4C06](calls/4C.md#s4C06) | [1B:5657](rom.md#p1B5657) | `DialogInit` | Return | Save the dialog callback address HL and page A at $8003–$8005, save the context and disable the previous key override. |
| [$4C09](calls/4C.md#s4C09) | [1B:56BC](rom.md#p1B56BC) | `GetDialogNumOP1` | Return | Load dialog number A into OP1 and clear its guard bytes. |
| [$4C0C](calls/4C.md#s4C0C) | [1B:56CA](rom.md#p1B56CA) | `SetDialogNumOP1` | Return | Store the real in OP1 in dialog slot A. |
| [$4C0F](calls/4C.md#s4C0F) | [1B:56DF](rom.md#p1B56DF) | `GetDialogNumHL` | Return | Return the address of dialog number A in HL. |
| [$4C12](calls/4C.md#s4C12) | [1B:56F3](rom.md#p1B56F3) | `CheckInclusiveBounds` | Return | Check OP2 ≤ OP1 ≤ OP3. Carry from the first comparison transfers to ErrArgument. Copy OP3 into OP2 and compare again. Z or C now returns normally, otherwise jump to ErrArgument. OP2 no longer holds the lower bound on success. |
| [$4C15](calls/4C.md#s4C15) | [1B:5690](rom.md#p1B5690) | `SetDialogKeyOverride` | Return | Install a routine to handle dialog keys. |
| [$4C18](calls/4C.md#s4C18) | [1B:569B](rom.md#p1B569B) | `ResDialogKeyOverride` | Return | Disable the dialog key override. |
| [$4C1B](calls/4C.md#s4C1B) | [1B:5444](rom.md#p1B5444) | `ForceDialogKeypress` | Return | Handle a supplied key as a dialog keypress. |
| [$4C1E](calls/4C.md#s4C1E) | [1B:538B](rom.md#p1B538B) | `DialogStartGetKey` | Return | Begin reading keys for the specified dialog item. |
| [$4C21](calls/4C.md#s4C21) | [1B:5391](rom.md#p1B5391) | `StartDialog_Override` | [UI return](live.md#monitor) | Start a dialog with a caller-supplied key handler. |
| [$4C24](calls/4C.md#s4C24) | [1B:56A0](rom.md#p1B56A0) | `CallDialogCallback` | Return | Invoke the dialog callback if enabled. |
| [$4C27](calls/4C.md#s4C27) | [1B:56AC](rom.md#p1B56AC) | `SetDialogCallback` | Return | Save the page and address of the dialog callback and enable it. |
| [$4C2A](calls/4C.md#s4C2A) | [1B:5674](rom.md#p1B5674) | `ResDialogCallback` | Return | Disable the dialog callback. |
| [$4C2D](calls/4C.md#s4C2D) | [1B:56EA](rom.md#p1B56EA) | `CopyDialogNum` | Return | Copy dialog number B into slot C through OP1. |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | `_MemClear` | Return | Fill a block starting at HL with zeros. |
| [$4C33](calls/4C.md#s4C33) | [1B:6D50](rom.md#p1B6D50) | `_MemSet` | Return | Fill a block starting at HL with a repeated byte. |
| [$4C36](calls/4C.md#s4C36) | [1B:7035](rom.md#p1B7035) | `_ReloadAppEntryVecs` | Return | Restore application entry points used by the OS monitor. |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | `_PointOn` | Return | Set a pixel at integer graph coordinates in the graph buffer and on the display. |
| [$4C3C](calls/4C.md#s4C3C) | [00:199C](rom.md#p00199C) | `ExecuteNewPrgm` | [Monitor](live.md#monitor) | Create a protected TI-BASIC program from a name and length-prefixed token stream and start it. |
| [$4C3F](calls/4C.md#s4C3F) | [06:5636](rom.md#p065636) | `_StrLength` | Return | Count bytes up to the zero terminator and return the length in BC. |
| [$4C42](calls/4C.md#s4C42) | [01:5CC0](rom.md#p015CC0) | `VPutMapRec` | Return | Draw a small-font character from a glyph record and advance the pen. |
| [$4C45](calls/4C.md#s4C45) | [00:01CD](rom.md#p0001CD) | `GetCurrentPageSub` | Return | Read the caller’s mapped page. |
| [$4C48](calls/4C.md#s4C48) | [1D:610F](rom.md#p1D610F) | `_FindAppUp` | Return | Search upward through Flash for an application. |
| [$4C4B](calls/4C.md#s4C4B) | [1D:6113](rom.md#p1D6113) | `_FindAppDn` | Return | Search downward through Flash for an application. |
| [$4C4E](calls/4C.md#s4C4E) | [1D:61C0](rom.md#p1D61C0) | `_FindApp` | Return | Find the application named in OP1 and return its entry page and address in A and HL. |
| [$4C51](calls/4C.md#s4C51) | [1B:763C](rom.md#p1B763C) | `ExecuteApp` | [App entry](applications.md) | Looks up a Flash application by name and hands control to its entry point. A successful launch changes the active context and starts the app through the bank-switching code. A missing name raises error $28. |
| [$4C54](calls/4C.md#s4C54) | [1B:70EE](rom.md#p1B70EE) | `MonReset` | Return | Reset monitor state and apply the pending flag masks. |
| [$4C57](calls/4C.md#s4C57) | [1B:7042](rom.md#p1B7042) | `ClearParserSourceType` | Return | Preserves AF and clears only the first byte of the source descriptor. It branches to the store shared with $4C5A. The remaining eight bytes are outside this store. |
| [$4C5A](calls/4C.md#s4C5A) | [1B:7046](rom.md#p1B7046) | `SetProtectedProgramSourceType` | Return | Preserves AF and writes 6 to the source type byte. TI assigns 6 to ProtProgObj. There is no VAT lookup or object conversion on this path. |
| [$4C5D](calls/4C.md#s4C5D) | [1B:5743](rom.md#p1B5743) | `MatchDialogByte` | Return | Search 18 bytes at 1B:5750 for A using CPIR. Reports equality in Z while preserving HL and BC. The table is distinct from the one at $4603. |
| [$4C60](calls/4C.md#s4C60) | [04:42EA](rom.md#p0442EA) | `_IBounds` | Return | Check integer graph coordinates against the drawing area, excluding the bottom row and right edge. |
| [$4C63](calls/4C.md#s4C63) | [04:42B3](rom.md#p0442B3) | `_IOffset` | Return | Convert graph coordinates to a byte offset in HL and a pixel mask in A. |
| [$4C66](calls/4C.md#s4C66) | [1B:6D88](rom.md#p1B6D88) | `_DrawCirc2` | Return | Draw a circle using arguments on the Floating Point Stack. |
| [$4C69](calls/4C.md#s4C69) | [00:03A0](rom.md#p0003A0) | `_CanAlphIns` | Return | Cancel alphabetic entry and insertion state. |
| [$4C6C](calls/4C.md#s4C6C) | [00:076E](rom.md#p00076E) | `cxRedisp` | Return | Call the current context’s redisplay entry point. |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | `_GetBaseVer` | Return | Read the major and minor OS version numbers in A and B. |
| [$4C72](calls/4C.md#s4C72) | [00:1086](rom.md#p001086) | `_OPSet0DE` | Return | Write a nine-byte real zero at DE without touching the guard bytes. |
| [$4C75](calls/4C.md#s4C75) | [1B:5100](rom.md#p1B5100) | `_AppGetCbl` | Return | Request a variable from a Calculator-Based Laboratory device over the link port. |
| [$4C78](calls/4C.md#s4C78) | [1B:5125](rom.md#p1B5125) | `_AppGetCalc` | Return | Request a variable from another calculator over the link port. |
| [$4C7B](calls/4C.md#s4C7B) | [19:612E](rom.md#p19612E) | `_SaveDisp` | Return | Copy the LCD image to the buffer at HL. |
| [$4C7E](calls/4C.md#s4C7E) | [1B:767F](rom.md#p1B767F) | `_SetIgnoreKey` | Return | Set the flag to ignore a key. |
| [$4C81](calls/4C.md#s4C81) | [1B:7684](rom.md#p1B7684) | `_SetSendThisKeyBack` | Return | Queue the key in A for the keyboard handler. |
| [$4C84](calls/4C.md#s4C84) | [1B:7675](rom.md#p1B7675) | `_DisableApd` | Return | Disable Automatic Power Down (APD). |
| [$4C87](calls/4C.md#s4C87) | [1B:767A](rom.md#p1B767A) | `_EnableApd` | Return | Enable Automatic Power Down (APD). |
| [$4C8A](calls/4C.md#s4C8A) | [1B:709B](rom.md#p1B709B) | `EnterKeyLoop` | [Monitor](live.md#monitor) | Both stubs jump to 00:05F7, zero A and B there, replace SP from ($85BC), clear IY+12 bit 6 and enter key handling. The caller’s original stack is discarded. The purpose of the two separate stubs is unresolved. |
| [$4C8D](calls/4C.md#s4C8D) | [1B:7670](rom.md#p1B7670) | `_set2IY34` | Return | Set bit 2 of the monitor flag byte at $8A24. |
| [$4C90](calls/4C.md#s4C90) | [00:0A54](rom.md#p000A54) | `_forcecmd` | [UI return](live.md#monitor) | Switch to the home screen command context. |
| [$4C93](calls/4C.md#s4C93) | [00:02AD](rom.md#p0002AD) | `_ApdSetup` | Return | Initialize the Automatic Power Down timer. |
| [$4C96](calls/4C.md#s4C96) | [1B:5762](rom.md#p1B5762) | `Get_NumKey` | Return | Wait for a numeric key and return its scan code. |
| [$4C99](calls/4C.md#s4C99) | [1B:70FC](rom.md#p1B70FC) | `AppSetup` | Return | Prepare the OS monitor for an application and apply pending flag masks. |
| [$4C9C](calls/4C.md#s4C9C) | [00:0284](rom.md#p000284) | `HandleLinkActivity` | Return | Wait for an interrupt while handling link activity. |
| [$4C9F](calls/4C.md#s4C9F) | [1B:709E](rom.md#p1B709E) | `EnterKeyLoop` | [Monitor](live.md#monitor) | Both stubs jump to 00:05F7, zero A and B there, replace SP from ($85BC), clear IY+12 bit 6 and enter key handling. The caller’s original stack is discarded. The purpose of the two separate stubs is unresolved. |
| [$4CA2](calls/4C.md#s4CA2) | [1B:5A56](rom.md#p1B5A56) | `_ReleaseSedit` | Return | Restore the saved editor callback and leave the small-font editor. |
| [$4CA5](calls/4C.md#s4CA5) | [1B:57CE](rom.md#p1B57CE) | `_initsmalleditline` | Return | Prepare a line for editing in the small font. |
| [$4CA8](calls/4C.md#s4CA8) | [1B:57F0](rom.md#p1B57F0) | `_startsmalledit` | [UI return](live.md#monitor) | Edit a small-font line and return the terminating key. In the expression editor, ENTER evaluates the line into OP1. |
| [$4CAB](calls/4C.md#s4CAB) | [1B:58CB](rom.md#p1B58CB) | `RouteEditorKey` | Return | With IY+43 bit 6 set and A below 6, stores A in kbdKey, calls $4E25 then $4E22 and checks for $28. Other paths enter edit-buffer and expression processing. |
| [$4CAE](calls/4C.md#s4CAE) | [01:61DA](rom.md#p0161DA) | `_SGetTokString` | Return | Expand a token into a counted string for small-font display. |
| [$4CB1](calls/4C.md#s4CB1) | [01:5CE2](rom.md#p015CE2) | `_LoadPattern` | Return | Load the width and dot pattern of a small-font character. |
| [$4CB4](calls/4C.md#s4CB4) | [1B:5DCC](rom.md#p1B5DCC) | `_SStringLength` | Return | Measure the pixel width of a counted string in the small font. |
| [$4CB7](calls/4C.md#s4CB7) | [1B:5C50](rom.md#p1B5C50) | `RestorePenColumn` | Return | Copy the saved column at $817B to penCol ($86D7), preserving AF. Called through the bank gate at 00:36F1. |
| [$4CBA](calls/4C.md#s4CBA) | [1B:5A89](rom.md#p1B5A89) | `RestoreEditorDisplay` | Return | Selects 64 rows from appBackUpScreen, preserves the split-screen flag byte around the display helper and reloads penCol/penRow from $819B. The later continuation depends on editor state. |
| [$4CBD](calls/4C.md#s4CBD) | [1B:5A7B](rom.md#p1B5A7B) | `DoNothing` | Return | Return immediately with the caller’s registers intact. |
| [$4CC0](calls/4C.md#s4CC0) | [1B:5A44](rom.md#p1B5A44) | `RestoreEditorFrame` | Return | Shared nonlocal return. Clears A, replaces SP from ($9D88), pushes words at $818F, $818D and $818B in that order, and returns through the last word pushed. Requires a saved frame. An ordinary CALL return address is abandoned. |
| [$4CC3](calls/4C.md#s4CC3) | [1B:5A2C](rom.md#p1B5A2C) | `SaveEditorDisplay` | Return | Shared entry. Saves penCol/penRow to $819B, disables two editor flags and passes appBackUpScreen to a display capture helper. The paired entry at $4CBA reloads those coordinates. |
| [$4CC6](calls/4C.md#s4CC6) | [1B:5A7C](rom.md#p1B5A7C) | `EnterSmallEditor` | Return | Runs 1B:588E and sets IY+42 bit 1. Calls a bank gate and jumps to the editor path at 1B:63EE. Shares setup with $4CEA. In a one-cell editor, refreshed the selected record and both editor status bytes. The inline bank gate at $3829 reaches 03:4C95, also exposed as $4780. |
| [$4CC9](calls/4C.md#s4CC9) | [1B:5CF4](rom.md#p1B5CF4) | `InitializeEditorZero` | Return | Clears A and falls into $4CF6. The shared code records DE at $81B1 before preparing pen coordinates. Further field meanings remain uncertain. |
| [$4CCC](calls/4C.md#s4CCC) | [1B:5C59](rom.md#p1B5C59) | `RenderEditorTail` | Return | Saves penCol and starts from editTail. Peeks tokens and follows the small-font conversion and rendering paths, including blank filling. The exact clipping policy needs a live display fixture. For tail 34 the routine draws both digits, records the end, intermediate and initial pen columns in descending order at $819D and restores penCol. |
| [$4CCF](calls/4C.md#s4CCF) | [1B:5B53](rom.md#p1B5B53) | `BlankToEditorEdge` | Return | Computes the remaining width from ($8179)+1 minus penCol. Skips filling when the pen is already past the edge. Otherwise uses small-font output and blank drawing. Preserves the caller’s register pairs and horizontal position. |
| [$4CD2](calls/4C.md#s4CD2) | [1B:5AE1](rom.md#p1B5AE1) | `RenderBeforeCursor` | Return | Saves the pen position and appFlags, disables auto-scroll and checks editCursor against editTop before scanning previous tokens. The alternate entry $4CF0 starts one token farther back. |
| [$4CD5](calls/4C.md#s4CD5) | [1B:5DEA](rom.md#p1B5DEA) | `MeasureEditorToken` | Return | Preserves BC, sets B=1 and enters the same text processing loop as $4CF9. The loop reads length-prefixed data and tracks pen position. With DE=$35 it records a width of four at $81B0 and leaves the pen and LCD unchanged. |
| [$4CD8](calls/4C.md#s4CD8) | [06:4635](rom.md#p064635) | `SeekErrorOffset` | Return | Moves the gap to the beginning via $4927, then advances by whole tokens using $4906 until the cursor reaches the byte offset derived from errOffset or runs out of text. A zero offset stops immediately. |
| [$4CDB](calls/4C.md#s4CDB) | [1B:6282](rom.md#p1B6282) | `_initsmalleditBox` | Return | Prepare a box for editing in the small font. |
| [$4CDE](calls/4C.md#s4CDE) | [1B:5A89](rom.md#p1B5A89) | `RestoreEditorDisplay` | Return | Selects 64 rows from appBackUpScreen, preserves the split-screen flag byte around the display helper and reloads penCol/penRow from $819B. The later continuation depends on editor state. |
| [$4CE1](calls/4C.md#s4CE1) | [1B:6295](rom.md#p1B6295) | `EmptyHook` | Return | Add E to A and return. Entering the $83 byte as code executes ADD A,E. |
| [$4CE4](calls/4C.md#s4CE4) | [1B:5A44](rom.md#p1B5A44) | `RestoreEditorFrame` | Return | Shared nonlocal return. Clears A, replaces SP from ($9D88), pushes words at $818F, $818D and $818B in that order, and returns through the last word pushed. Requires a saved frame. An ordinary CALL return address is abandoned. |
| [$4CE7](calls/4C.md#s4CE7) | [1B:5A2C](rom.md#p1B5A2C) | `SaveEditorDisplay` | Return | Shared entry. Saves penCol/penRow to $819B, disables two editor flags and passes appBackUpScreen to a display capture helper. The paired entry at $4CBA reloads those coordinates. |
| [$4CEA](calls/4C.md#s4CEA) | [1B:63D3](rom.md#p1B63D3) | `InitializeEquationEditor` | Return | Calls the shared initialization helper, sets IY+42 bit 1, zeroes line index $8198 and enters equation edit setup. A later flag selects the cursor path. After an empty $4CA5 session, all three lower edit pointers end at $9DB9 and the last at $9DCD. The resulting span is 20 bytes. |
| [$4CED](calls/4C.md#s4CED) | [01:6354](rom.md#p016354) | `_ClearRow` | Return | Clear one eight-pixel text row on the LCD. |
| [$4CF0](calls/4C.md#s4CF0) | [1B:5AC3](rom.md#p1B5AC3) | `LocatePreviousEditorToken` | Return | Checks editCursor against editTop and tests the preceding byte for a two-byte token prefix. Shares the processing tail of $4CD2. This is a look-back operation. Its output convention remains uncertain. |
| [$4CF3](calls/4C.md#s4CF3) | [1B:5BD7](rom.md#p1B5BD7) | `PrepareEditorCursor` | Return | Uses a blank and width 1 as defaults. A nonempty buffer selects a token-dependent path. Stores the resulting width at $81A0 and $81A8 and updates the byte at $844E. |
| [$4CF6](calls/4C.md#s4CF6) | [1B:5CF5](rom.md#p1B5CF5) | `InitializeEditorWithMode` | Return | Stores DE at $81B1, saves caller AF and calls two setup helpers. The neighboring entry $4CC9 forces A=0. Later processing uses the edit buffer and pen position. |
| [$4CF9](calls/4C.md#s4CF9) | [1B:5DE4](rom.md#p1B5DE4) | `DrawEditorTokenBackward` | Return | Preserves BC, clears A and B and joins the $4CD5 loop at 1B:5DED. Both paths call a string conversion helper before reading the length byte. With DE=$35 it moves left by four pixels before drawing 5 and records both the new and old pen columns. |
| [$4CFC](calls/4C.md#s4CFC) | [1B:5EC9](rom.md#p1B5EC9) | `SeekEditorStart` | Return | Uses editTop and penCol+1 when moving the gap backward. Checks for changes to penRow or the scroll flag. In a single line of six digits it leaves the cursor at the start. |
| [$4CFF](calls/4C.md#s4CFF) | [1B:5F15](rom.md#p1B5F15) | `SeekEditorEnd` | Return | Uses editBtm and the current pen coordinates when moving the gap forward. Checks for changes to penRow or the scroll flag. In the single-line fixture it moves all six digits before the gap. |

<a id="q4D"></a>
## $4Dxx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4D02](calls/4D.md#s4D02) | [1B:5F56](rom.md#p1B5F56) | `CursorLeftRedraw` | Return | Called by the cursor-left path. Saves pen coordinates, sets IY+42 bit 7 around helper 1B:5F8D and uses the resulting flag to choose $8177 or $817B. Shares redraw logic with $4D05. |
| [$4D05](calls/4D.md#s4D05) | [1B:5FC6](rom.md#p1B5FC6) | `RedrawFollowingText` | Return | Saves the line index and pen coordinates, starts at editTail and temporarily disables auto-scroll. Peeks tokens, renders strings and reaches the remaining-lines helper. With $8198=0 the first digit after the gap is drawn and the original pen is restored. |
| [$4D08](calls/4D.md#s4D08) | [1B:6005](rom.md#p1B6005) | `RenderSmallTokenString` | Return | Converts a token through SGetTokString then calls the length-prefixed renderer at 1B:6048. Both the edit-tail and token-output paths use it. For DE=$35 the five ink rows start one pixel below penRow. The pen advances by four. |
| [$4D0B](calls/4D.md#s4D0B) | [1B:600C](rom.md#p1B600C) | `RedrawAfterInsert` | Return | Starts at editCursor and moves back twice using GetPrevTok. Measures the converted token, adjusts the pen and invokes the length-prefixed renderer. Can redraw following text when the scroll flag is set. |
| [$4D0E](calls/4D.md#s4D0E) | [1B:6048](rom.md#p1B6048) | `WalkCountedField` | Return | B receives the count at HL. Return on zero, otherwise pass bytes to $4D11 until the two positions at $8198 and $81B7 match or B runs out. With bit 5 of IY+$2A set the same input is retried. |
| [$4D11](calls/4D.md#s4D11) | [1B:6067](rom.md#p1B6067) | `HandleEditorCharacter` | Return | A=$D6 takes the line-advance path directly. Other bytes pass through a glyph-width check and can request a line advance. Saves and restores AF, BC, DE and HL. |
| [$4D14](calls/4D.md#s4D14) | [1B:60A1](rom.md#p1B60A1) | `AdvanceEditorLine` | Return | Loads penCol from $8177 and advances the line index at $8198. With auto-scroll off, adds six pixels to penRow. At the height limit with auto-scroll enabled a separate path prepares a scrolling region via $4D17. |
| [$4D17](calls/4D.md#s4D17) | [1B:60E9](rom.md#p1B60E9) | `PrepareEditorScroll` | Return | Stages two words in OP1 from $81B5 and $81B3, in that order. B is initialized to the line count minus one. For a single line E gets the row command ($8178)+$80 and C holds a six-pixel step. |
| [$4D1A](calls/4D.md#s4D1A) | [1B:610D](rom.md#p1B610D) | `RetreatEditorLine` | Return | Decrements the line index at $8198. Without auto-scroll a zero index wraps to $FF. On this path penRow decreases by six. Underflow with auto-scroll takes a separate redraw path. |
| [$4D1D](calls/4D.md#s4D1D) | [1B:6144](rom.md#p1B6144) | `ScrollEditorUpOrDown` | Return | Preserves AF, BC, DE, HL and IX. Turns off the run indicator before scrolling, uses the configured line count and calls AppScreenUpDown. Reached from the underflow branch of $4D1A. |
| [$4D20](calls/4D.md#s4D20) | [1B:6211](rom.md#p1B6211) | `RenderTailToBottom` | Return | Takes the interval from editTail to editBtm, disables auto-scroll temporarily and peeks tokens with BUFPEEK2. The loop can render text or blank the line remainder. With $8198=0 the first digit after the gap is drawn and the pen stays four pixels to the right. |
| [$4D23](calls/4D.md#s4D23) | [1B:6247](rom.md#p1B6247) | `FinishEditorLines` | Return | Compares the line index at $8198 with the limit at $81B7 and advances through remaining lines. Restores the original pen position and line index on exit. The equal case exits without drawing. |
| [$4D26](calls/4D.md#s4D26) | [07:54AB](rom.md#p0754AB) | `_AppScreenUpDown` | Return | Scroll bands of text vertically on the LCD. |
| [$4D29](calls/4D.md#s4D29) | [07:54BA](rom.md#p0754BA) | `_AppScreenUpDown1` | Return | Copy text bands vertically using the alternate scrolling entry. |
| [$4D2C](calls/4D.md#s4D2C) | [1B:6406](rom.md#p1B6406) | `CheckEditorRestore` | Return | Carry on entry jumps directly to $4CDE. Otherwise calls 1B:5A2C and returns early for penRow below 51. Larger rows enter additional display processing. |
| [$4D2F](calls/4D.md#s4D2F) | [1B:57BA](rom.md#p1B57BA) | `_initsmalleditlinevar` | Return | Prepare a variable for editing on a small-font line. |
| [$4D32](calls/4D.md#s4D32) | [1B:57C4](rom.md#p1B57C4) | `_initsmalleditlineop1` | Return | Prepare the OP1 input for editing on a small-font line. |
| [$4D35](calls/4D.md#s4D35) | [1B:626E](rom.md#p1B626E) | `_initsmalleditboxvar` | Return | Prepare a variable for editing in a small-font box. |
| [$4D38](calls/4D.md#s4D38) | [1B:6278](rom.md#p1B6278) | `_initsmalleditboxop1` | Return | Prepare the OP1 input for editing in a small-font box. |
| [$4D3B](calls/4D.md#s4D3B) | [06:5DB8](rom.md#p065DB8) | `ResetAndQueueEditorText` | Return | Clears the gap buffer through $4936, temporarily sets IY+12 bit 0 and calls the editor loop. A carry exit skips the final assignment of rclQueue to editCursor. |
| [$4D3E](calls/4D.md#s4D3E) | [1B:5397](rom.md#p1B5397) | `StartDialogWithIndex` | [UI return](live.md#monitor) | Alternate entry to StartDialog. $4C03 zeroes A at 1B:5396, then falls into this entry at 1B:5397. The alternate entry preserves the initial A long enough to store it at $8033, calls $4C18 to disable key override, resets $8006 and the text cursor, and consults $8033 during item traversal. This fits the RestartDialog description more closely than the unaligned $4C3E. The original spelling remains a hypothesis. |
| [$4D41](calls/4D.md#s4D41) | [00:25AF](rom.md#p0025AF) | `ErrCustom1` | Error handler | Raise custom error $AB and resume at the saved error handler. |
| [$4D44](calls/4D.md#s4D44) | [00:25B3](rom.md#p0025B3) | `ErrCustom2` | Error handler | Raise custom error $AC and resume at the saved error handler. |
| [$4D47](calls/4D.md#s4D47) | [1B:74CF](rom.md#p1B74CF) | `AppStartMouse` | Return | Start keyboard control of the application’s on-screen pointer. |
| [$4D4A](calls/4D.md#s4D4A) | [1B:74D2](rom.md#p1B74D2) | `PrepareThenWaitForKey` | Return | Calls $4D50 and falls into $4D4D. Entry at the latter skips display preparation. |
| [$4D4D](calls/4D.md#s4D4D) | [1B:74D5](rom.md#p1B74D5) | `WaitForEditorKey` | Return | Sets IY+44 bit 0, enables interrupts, halts and checks for a key. A zero key repeats. A nonzero key disables interrupts, saves the word at $986D to $8122 and clears the wait flag. Several key paths reenter this loop. |
| [$4D50](calls/4D.md#s4D50) | [1B:73AF](rom.md#p1B73AF) | `PrepareEditorMasks` | Return | Sets bit 1 and clears bit 2 at IY+44, then tests mask data at $8102 and $8117. Nonempty masks enter the LCD processing helper at 1B:73F2. The empty-mask fixture takes the early return. |
| [$4D53](calls/4D.md#s4D53) | [1B:73A5](rom.md#p1B73A5) | `AppEraseMouse` | Return | Remove the application pointer from the display and update its visibility flags. |
| [$4D56](calls/4D.md#s4D56) | [1B:7186](rom.md#p1B7186) | `InitializeMouseState` | Return | Disables the cursor and run indicator, writes row 31 and column 48 at $986D and copies 26 bytes of template state to $8100. AppStartMouse calls it before drawing and waiting for keys. |
| [$4D59](calls/4D.md#s4D59) | [1B:642E](rom.md#p1B642E) | `IndexTimesTwelve` | Return | Mask A with $7F. Two doublings produce 4×index, transferred to DE via the stack. Adding DE twice yields 12×index in HL. |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | `_ClearRect` | Return | Erase the pixels in a rectangle, including its edges. |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | `_InvertRect` | Return | Reverse the color of every pixel in a rectangle. |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | `_FillRect` | Return | Turn on all pixels in a rectangle. |
| [$4D65](calls/4D.md#s4D65) | [1B:762C](rom.md#p1B762C) | `AppUpdateMouse` | Return | Process pointer input and update the saved position. |
| [$4D68](calls/4D.md#s4D68) | [1B:7293](rom.md#p1B7293) | `ProcessEditorMasks` | Return | When IY+44 bit 7 is clear, passes two mask pointers ($8102 and $810E) and two work buffers ($811A and $811E) to the same helper, using adjacent LCD columns. The alternate path requires further review. |
| [$4D6B](calls/4D.md#s4D6B) | [01:6031](rom.md#p016031) | `RestoreTextState` | Return | Load the row and column from textShadCur, restore $8A02 from $858B, then OR the saved byte at $858C into textFlags with bit 4 excluded. Existing textFlags bits are retained. |
| [$4D6E](calls/4D.md#s4D6E) | [1B:6BAE](rom.md#p1B6BAE) | `_initcellbox` | Return | Set the bounds, mode bitmap and cursor options for a box of selectable cells. |
| [$4D71](calls/4D.md#s4D71) | [1B:6C21](rom.md#p1B6C21) | `_drawcell` | Return | Draw the cell selected by A. |
| [$4D74](calls/4D.md#s4D74) | [1B:6C2B](rom.md#p1B6C2B) | `DrawCellFromB` | Return | Copies B to A before entering $4DA1. Selects a cell record and temporarily uses its relocated pen coordinates. The caller’s pen position is restored. |
| [$4D77](calls/4D.md#s4D77) | [1B:6C13](rom.md#p1B6C13) | `_invertcell` | Return | Reverse the display colors of cell A. |
| [$4D7A](calls/4D.md#s4D7A) | [1B:6D2C](rom.md#p1B6D2C) | `_setcelloverride` | Return | Install a page and address for custom cell handling. |
| [$4D7D](calls/4D.md#s4D7D) | [1B:6516](rom.md#p1B6516) | `_DrawRectBorder` | Return | Draw just the outline of a rectangle. |
| [$4D80](calls/4D.md#s4D80) | [1B:6C05](rom.md#p1B6C05) | `_ClearCell` | Return | Erase the contents of cell A. |
| [$4D83](calls/4D.md#s4D83) | [1B:6BF9](rom.md#p1B6BF9) | `_covercell` | Return | Cover the display area of cell A. |
| [$4D86](calls/4D.md#s4D86) | [1B:6512](rom.md#p1B6512) | `_EraseRectBorder` | Return | Erase the outline of a rectangle. |
| [$4D89](calls/4D.md#s4D89) | [1B:643A](rom.md#p1B643A) | `_FillRectPattern` | Return | Tile a bitmap pattern across a rectangle. |
| [$4D8C](calls/4D.md#s4D8C) | [1B:654B](rom.md#p1B654B) | `_DrawRectBorderClear` | Return | Draw a rectangular outline and clear the interior. |
| [$4D8F](calls/4D.md#s4D8F) | [1B:7636](rom.md#p1B7636) | `WaitWithAlternateMask` | Return | Sets IY+44 bit 7 to select the alternate branch in $4D68, then jumps into the wait loop at $4D4D. |
| [$4D92](calls/4D.md#s4D92) | [04:40AD](rom.md#p0440AD) | `StyledPointStep` | Return | Called on the graph-style branch of IPoint. Uses the state byte at $9668 to select a path and $966C as a step counter. Tests $9775 when choosing the sign of the vertical adjustment. In style zero, the default divisor is 2. It selects odd columns and fills vertically from C up to but excluding the limit at $966D. Other style paths remain under review. |
| [$4D95](calls/4D.md#s4D95) | [04:401B](rom.md#p04401B) | `VerticalLine` | Return | Draw a vertical line at the selected graph column. |
| [$4D98](calls/4D.md#s4D98) | [04:4304](rom.md#p044304) | `_IBoundsFull` | Return | Check integer coordinates against the full display, including the outermost pixels. |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | `_DisplayImage` | Return | Draw a bitmap with its top left corner at row D and column E. |
| [$4D9E](calls/4D.md#s4D9E) | [1B:68A6](rom.md#p1B68A6) | `MergeMaskedPixels` | Return | Computes (A AND mask) OR (old AND NOT mask), where mask is the byte at HL. A branch selects a buffer byte through ($8661) or the LCD read path. C holds the combined byte. The buffer-only path skips the final data-port write. |
| [$4DA1](calls/4D.md#s4DA1) | [1B:6C2C](rom.md#p1B6C2C) | `PreservePenAroundDraw` | Return | Saves the penCol/penRow word on the processor stack, calls 1B:6C38 and restores that word. The contents drawn depend on the helper and caller state. |
| [$4DA4](calls/4D.md#s4DA4) | [1B:72F7](rom.md#p1B72F7) | `AdjustThenRestore` | Return | Calls $4DBF and falls through to $4DCE. The coordinate adjustment therefore uses the old flags. |
| [$4DA7](calls/4D.md#s4DA7) | [1B:719E](rom.md#p1B719E) | `ShiftPairedRowsLeft` | Return | For each byte pair, double (DE), rotate (HL) left through its carry, and increment both pointers. Each pair is independent. B controls DJNZ, so zero means 256 pairs. |
| [$4DAA](calls/4D.md#s4DAA) | [1B:71AA](rom.md#p1B71AA) | `ShiftSavedMouseBytesUp` | Return | At rows below 61 writes outgoing bytes through $4DB3. LDDR shifts seven bytes from $811A–$8120 up one address. Mode bits 3 and 4 control refills. Compare $4DAD. |
| [$4DAD](calls/4D.md#s4DAD) | [1B:71E7](rom.md#p1B71E7) | `ShiftSavedDisplayBytes` | Return | Writes the leading byte of each four-byte block and shifts seven bytes from $811B down to $811A. IY+44 bits 3 and 4 independently suppress refilling the blocks. |
| [$4DB0](calls/4D.md#s4DB0) | [1B:721B](rom.md#p1B721B) | `AdvanceClippedPointer` | Return | Returns HL advanced by up to three bytes. Subtracts the byte at $986D from 63 in eight bits, then clamps the unsigned result to three. Out-of-range inputs above 63 wrap before clipping. $4DB3 reads from the resulting pointer. |
| [$4DB3](calls/4D.md#s4DB3) | [1B:7230](rom.md#p1B7230) | `WriteClippedDisplayByte` | Return | Advances HL via $4DB0, loads A from the new address and falls into $4DB6. |
| [$4DB6](calls/4D.md#s4DB6) | [1B:7234](rom.md#p1B7234) | `WriteDisplayByte` | Return | Saves A in B, returns Z when ($8101)+C equals $2C, otherwise prepares two LCD commands and outputs B to port $11. The second command clamps ($8100)+D to $BF. |
| [$4DB9](calls/4D.md#s4DB9) | [1B:7256](rom.md#p1B7256) | `ReadDisplayByte` | Return | Returns Z when ($8101)+C equals $2C. Otherwise sets the LCD address, performs a dummy read and stores the second port $11 read at HL. |
| [$4DBC](calls/4D.md#s4DBC) | [1B:7253](rom.md#p1B7253) | `ReadClippedDisplayByte` | Return | Advances HL via $4DB0 before entering the read path at $4DB9. The early return still leaves HL advanced. |
| [$4DBF](calls/4D.md#s4DBF) | [1B:7281](rom.md#p1B7281) | `AdjustCoordinate` | Return | Updates $8100 in place. IY+44 bit 5 requests decrement and bit 6 requests increment. Both operations can occur and cancel. $4DA4 invokes this before the shared restore tail. |
| [$4DC2](calls/4D.md#s4DC2) | [1B:73B7](rom.md#p1B73B7) | `ProcessMouseColumns` | Return | Sets the LCD auto-increment mode and tests mask bytes at $8102 and $8117 to select columns. The empty case can return before drawing. Both draw and erase paths share this tail. |
| [$4DC5](calls/4D.md#s4DC5) | [1B:73F2](rom.md#p1B73F2) | `ApplyMouseColumnMask` | Return | Sets the LCD command, then branches on IY+45 bit 2 and IY+44 bit 2. Combines mask data at HL with saved bytes at DE. Some paths temporarily exchange HL with a stack word and should be treated as internal continuations. With the two bits clear it reads four LCD rows into DE, processes a three-byte mask per row, and replaces each saved byte by its AND with the first mask byte. |
| [$4DC8](calls/4D.md#s4DC8) | [04:438C](rom.md#p04438C) | `_CPoint` | Return | Convert the real coordinates in OP1 and OP2 to pixels and plot the point. |
| [$4DCB](calls/4D.md#s4DCB) | [1D:4022](rom.md#p1D4022) | `DeleteApp` | Return | Request deletion of a Flash application. The missing-application path sets carry and leaves Flash unchanged. |
| [$4DCE](calls/4D.md#s4DCE) | [1B:72FA](rom.md#p1B72FA) | `RestoreCoordinatePair` | Return | Copies the word at $8122 to $986D and conditionally calls $73AF before clearing IY+44 and IY+45. The fixture sets IY+45 bit 4 to skip that helper. |
| [$4DD1](calls/4D.md#s4DD1) | [1B:6943](rom.md#p1B6943) | `_setmodecellflag` | Return | Set the selected cell’s bit in the mode bitmap. |
| [$4DD4](calls/4D.md#s4DD4) | [1B:6949](rom.md#p1B6949) | `_resetmodecellflag` | Return | Clear the selected cell’s bit in the mode bitmap. |
| [$4DD7](calls/4D.md#s4DD7) | [1B:6952](rom.md#p1B6952) | `_ismodecellset` | Return | Test the selected cell’s bit in the mode bitmap. |
| [$4DDA](calls/4D.md#s4DDA) | [1B:695A](rom.md#p1B695A) | `_getmodecellflag` | Return | Read the byte containing the selected cell’s mode bit. |
| [$4DDD](calls/4D.md#s4DDD) | [1B:69AB](rom.md#p1B69AB) | `LoadCurrentCell` | Return | Reads the active cell index at $8162 and falls into $4E49. The one-cell test verifies the entire staged record including its relocated coordinate word. |
| [$4DE0](calls/4D.md#s4DE0) | [1B:69EC](rom.md#p1B69EC) | `_CellBoxManager` | Return | Manage key input and selection in a box of cells. |
| [$4DE3](calls/4D.md#s4DE3) | [1B:69EF](rom.md#p1B69EF) | `_startnewcell` | Return | Load the newly selected cell and begin processing input. |
| [$4DE6](calls/4D.md#s4DE6) | [1B:69CE](rom.md#p1B69CE) | `PrepareCellCursor` | Return | Disables interrupts and loads the current cell. A clear bit 0 of $812B returns immediately. Otherwise installs the cursor hook for 1B:6AE6 and adjusts cursor flags before turning it on. |
| [$4DE9](calls/4D.md#s4DE9) | [1B:6AE7](rom.md#p1B6AE7) | `_CellCursorHandle` | Return | Save the active cell for cursor updates and process its cursor callback. |
| [$4DEC](calls/4D.md#s4DEC) | [1B:6C25](rom.md#p1B6C25) | `DispatchCellDraw` | Return | Moves the cell index from A to B and supplies the operation in D to the override callback. A nonzero return exits. Otherwise the normal renderer at $4D74 receives B. |
| [$4DEF](calls/4D.md#s4DEF) | [1B:6D37](rom.md#p1B6D37) | `InvokeCellOverride` | Return | Counterpart to $4D7A. When IY+43 bit 1 is clear, returns Z immediately. Otherwise copies three bytes from $2BBD to $815A, forming a bank gate with the installed descriptor at $815D, then invokes it. Tested with the ROM row conversion routine. |
| [$4DF2](calls/4D.md#s4DF2) | [1B:6C02](rom.md#p1B6C02) | `_ClearCurCell` | Return | Clear the currently selected cell. |
| [$4DF5](calls/4D.md#s4DF5) | [1B:6C1E](rom.md#p1B6C1E) | `_drawcurcell` | Return | Redraw the currently selected cell. |
| [$4DF8](calls/4D.md#s4DF8) | [1B:6C10](rom.md#p1B6C10) | `_invertcurcell` | Return | Invert the currently selected cell. |
| [$4DFB](calls/4D.md#s4DFB) | [1B:6BF6](rom.md#p1B6BF6) | `_covercurcell` | Return | Cover the currently selected cell. |
| [$4DFE](calls/4D.md#s4DFE) | [1B:6B24](rom.md#p1B6B24) | `_BlinkCell` | Return | Toggle the blink state of a specified cell. |

<a id="q4E"></a>
## $4Exx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4E01](calls/4E.md#s4E01) | [1B:6B2A](rom.md#p1B6B2A) | `_BlinkCellNoLookUp` | Return | Toggle blinking using the cell record already loaded. |
| [$4E04](calls/4E.md#s4E04) | [1B:6B21](rom.md#p1B6B21) | `_BlinkCurCell` | Return | Toggle blinking for the current cell. |
| [$4E07](calls/4E.md#s4E07) | [1B:6B17](rom.md#p1B6B17) | `_BlinkCellToOn` | Return | Switch a specified cell to the visible blink phase. |
| [$4E0A](calls/4E.md#s4E0A) | [1B:6B1D](rom.md#p1B6B1D) | `_BlinkCellToOnNoLookUp` | Return | Switch the loaded cell record to the visible blink phase. |
| [$4E0D](calls/4E.md#s4E0D) | [1B:6B14](rom.md#p1B6B14) | `_BlinkCurCellToOn` | Return | Switch the current cell to the visible blink phase. |
| [$4E10](calls/4E.md#s4E10) | [1B:6ADC](rom.md#p1B6ADC) | `_BlinkCellToOff` | Return | Switch a specified cell to the hidden blink phase. |
| [$4E13](calls/4E.md#s4E13) | [1B:6AE2](rom.md#p1B6AE2) | `_BlinkCellToOffNoLookUp` | Return | Switch the loaded cell record to the hidden blink phase. |
| [$4E16](calls/4E.md#s4E16) | [1B:6AD9](rom.md#p1B6AD9) | `_BlinkCurCellToOff` | Return | Switch the current cell to the hidden blink phase. |
| [$4E19](calls/4E.md#s4E19) | [1B:6957](rom.md#p1B6957) | `CurrentCellBitmapByte` | Return | Uses the current index at $8162 in the same bitmap lookup as $4DDA. B receives the adjusted index, C the MSB-first mask, HL the byte address and A the entire byte. The byte boundary was checked at 7, 8 and 9. |
| [$4E1C](calls/4E.md#s4E1C) | [1B:6904](rom.md#p1B6904) | `RunCellSelectionLoop` | Return | Reads the current index and enters CellBoxManager. A=$04 exits. A=$29 enters the key translation path. Other results run a handler with interrupts disabled and repeat. |
| [$4E1F](calls/4E.md#s4E1F) | [1B:57E1](rom.md#p1B57E1) | `_startsmalleditreturn` | Return | Enter the small-font editor after saving the BCALL return frame so editing can resume the caller. |
| [$4E22](calls/4E.md#s4E22) | [1B:6937](rom.md#p1B6937) | `TranslateCellAction` | Return | A=$29 dispatches on D and E to populate kbdKey and keyExtend. Other values enter the cell-key handler with interrupts disabled and return $28 after EI. |
| [$4E25](calls/4E.md#s4E25) | [1B:69F9](rom.md#p1B69F9) | `ResolveCellNeighbor` | Return | Disables the cursor, clears its hook and loads the current record. Keys 1–4 select bytes $812E–$8131 into $816C and return $28. Key 5 returns $29 with DE from $8132. Larger keys return $04. |
| [$4E28](calls/4E.md#s4E28) | [1B:6A43](rom.md#p1B6A43) | `_CellkHandle` | Return | Process a key according to the flags in the active cell record. |
| [$4E2B](calls/4E.md#s4E2B) | [1B:63EE](rom.md#p1B63EE) | `_errchkalphabox` | Return | Refresh the selected cell and editor state during the alphabetic input check. |
| [$4E2E](calls/4E.md#s4E2E) | [1B:63F3](rom.md#p1B63F3) | `RebuildCellBox` | Return | Loads the stored corners from $8160 and $8172 and calls $4E37, preserving and restoring the active index at $8162. |
| [$4E31](calls/4E.md#s4E31) | [1B:6985](rom.md#p1B6985) | `ReadTableHeaderOrRecord` | Return | With A=1, reads the header byte at the pointer in $8157 (page $8156) into $812B. Other indices take a loop through $4E46. The table format beyond the first record remains provisional. |
| [$4E34](calls/4E.md#s4E34) | [1B:6BE6](rom.md#p1B6BE6) | `DrawCellsDescending` | Return | Stores A as the count at $8170, clears the selected index at $8162 and draws in descending order with B as the DJNZ counter. Callers should distinguish the stored count from the loop counter. |
| [$4E37](calls/4E.md#s4E37) | [1B:6BC5](rom.md#p1B6BC5) | `DrawCellBox` | Return | Saves HL and DE as the corners, clears the rectangle and optionally draws its border when $8174 is zero. Reads the group header and enters $4E34 with the count. |
| [$4E3A](calls/4E.md#s4E3A) | [1B:6A30](rom.md#p1B6A30) | `_eraseallcells` | Return | Erase the cells in the box and reset the selection. |
| [$4E3D](calls/4E.md#s4E3D) | [1B:694F](rom.md#p1B694F) | `_iscurmodecellset` | Return | Test the mode bit of the current cell. |
| [$4E40](calls/4E.md#s4E40) | [1B:6FD0](rom.md#p1B6FD0) | `LoadIndexedStringWindow` | Return | Uses A as a one-based string index after a two-byte table header. $1960 skips NUL-terminated strings using CPIR. $1951 then copies exactly 43 bytes into $812B, including bytes after a terminator. Both helpers temporarily map the page at $8156. |
| [$4E43](calls/4E.md#s4E43) | [1B:68E5](rom.md#p1B68E5) | `_initalphabox` | Return | Initialize an alphabetic input box from its bounds and character table. |
| [$4E46](calls/4E.md#s4E46) | [1B:6FE1](rom.md#p1B6FE1) | `LoadRelocatedRecord` | Return | Reads the second header byte as a string count, skips those strings, then locates a record. For A=1 the first 43 bytes are copied to $812B and the base at $8160 is added to the word at $812C. Later records use tag-dependent strides. |
| [$4E49](calls/4E.md#s4E49) | [1B:69AE](rom.md#p1B69AE) | `LoadCellRecord` | Return | Takes the index in A. IY+43 bit 3 permits an override with operation $2B. The default path handles group offsets and jumps to $4E46 to stage and relocate the record. |
| [$4E4C](calls/4E.md#s4E4C) | [1B:6C19](rom.md#p1B6C19) | `_drawblnkcell` | Return | Draw the cell saved for blinking, even if the selection has moved. |
| [$4E4F](calls/4E.md#s4E4F) | [1B:6BFD](rom.md#p1B6BFD) | `_ClearBlnkCell` | Return | Clear the cell saved for blinking. |
| [$4E52](calls/4E.md#s4E52) | [1B:6C0B](rom.md#p1B6C0B) | `_invertblnkcell` | Return | Invert the cell saved for blinking. |
| [$4E55](calls/4E.md#s4E55) | [1B:74E9](rom.md#p1B74E9) | `DispatchMouseKey` | Return | Saves the previous coordinates in $8122 and clears the waiting flag. Key 9 clears shift bit 3 and returns $0C. Direction keys enter movement paths. Several other codes jump back to waiting. |
| [$4E58](calls/4E.md#s4E58) | [1B:748D](rom.md#p1B748D) | `PositionMouseFromHL` | Return | Initializes at row 31, column 48. Compares the requested H and L against the center, issuing direction steps through $4E5B until each coordinate matches. The centered case returns immediately. |
| [$4E5B](calls/4E.md#s4E5B) | [1B:74BC](rom.md#p1B74BC) | `StepMouse` | Return | Saves AF and HL, calls $4E55, sets two movement flags and calls $4D68. Pops the saved AF word into BC so B receives the original key. |
| [$4E5E](calls/4E.md#s4E5E) | [18:7EF5](rom.md#p187EF5) | `ReadProgramString` | [UI return](live.md#monitor) | Read text for a TI-BASIC string variable. Input Str1 calls this entry from 18:4473. It clears bit 1 of $89F9 and opens the shared input editor at 18:7EFF. Typing 2+3 stores the three characters. Compare $4E61. |
| [$4E61](calls/4E.md#s4E61) | [18:7EFB](rom.md#p187EFB) | `ReadProgramExpression` | [UI return](live.md#monitor) | Read an expression for a TI-BASIC variable. Input X and Prompt X both call this entry from 18:44D7. It sets bit 1 of $89F9 before entering the editor shared with $4E5E. Typing 2+3 assigns the TI real 5 to X. |
| [$4E64](calls/4E.md#s4E64) | [18:7F8F](rom.md#p187F8F) | `WaitAfterResult` | Return | Sets the Done flag and enters a result-display path. Sets $8477 to $AA before entering the GetKey loop. Some keys repeat after display adjustments. With OP1 containing 7 or 24, right-aligns the digits on the first row. Pressing ENTER returns A=$F0, clears $8445 and restores $8477 to $F0. |
| [$4E67](calls/4E.md#s4E67) | [04:4008](rom.md#p044008) | `HorizontalLine` | Return | Draw a horizontal line at the selected graph row. |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | `_CreateAppVar` | Return | Create an AppVar with a Symbol Table entry, a two-byte length and space for the application’s data. |
| [$4E6D](calls/4E.md#s4E6D) | [00:1D23](rom.md#p001D23) | `_CreateProtProg` | Return | Allocate a protected program and its Symbol Table entry. |
| [$4E70](calls/4E.md#s4E70) | [00:1CF9](rom.md#p001CF9) | `CreateVar` | Return | Create the variable described in OP1, using HL for its size. |
| [$4E73](calls/4E.md#s4E73) | [07:570C](rom.md#p07570C) | `AsmComp` | Return | Compile hexadecimal assembly program text into a protected program of machine-code bytes. |
| [$4E76](calls/4E.md#s4E76) | [07:5769](rom.md#p075769) | `GetAsmSize` | Return | Count the machine-code bytes represented by pairs of hexadecimal digits. |
| [$4E79](calls/4E.md#s4E79) | [07:5786](rom.md#p075786) | `SquishPrgm` | Return | Pack hexadecimal digit pairs into bytes, skipping line breaks. |
| [$4E7C](calls/4E.md#s4E7C) | [07:57AA](rom.md#p0757AA) | `ExecutePrgm` | Return | Run an assembly program and resume the caller when the program returns. |
| [$4E7F](calls/4E.md#s4E7F) | [07:5886](rom.md#p075886) | `ChkFindSymAsm` | Return | Look up an assembly program and position HL past its identifying token. |
| [$4E82](calls/4E.md#s4E82) | [18:40C0](rom.md#p1840C0) | `ParsePrgmName` | Return | Read a program name from the token stream into OP1. |
| [$4E85](calls/4E.md#s4E85) | [02:6A40](rom.md#p026A40) | `_CSub` | Return | Subtract OP1 + i·OP2 from the complex number on the Floating Point Stack and pop both stacked components. |
| [$4E88](calls/4E.md#s4E88) | [02:6A43](rom.md#p026A43) | `_CAdd` | Return | Add OP1 + i·OP2 to the stacked complex number and pop both stacked components. |
| [$4E8B](calls/4E.md#s4E8B) | [02:6A52](rom.md#p026A52) | `_CSquare` | Return | Square the complex number whose real part is in OP1 and imaginary part is in OP2. |
| [$4E8E](calls/4E.md#s4E8E) | [02:6A55](rom.md#p026A55) | `_CMult` | Return | Multiply the stacked complex number by OP1 + i·OP2 and pop both stacked components. |
| [$4E91](calls/4E.md#s4E91) | [02:6A8E](rom.md#p026A8E) | `_CRecip` | Return | Calculate the reciprocal of OP1 + i·OP2. |
| [$4E94](calls/4E.md#s4E94) | [02:6A9B](rom.md#p026A9B) | `_CDiv` | Return | Divide the stacked complex number by OP1 + i·OP2 and pop both stacked components. |
| [$4E97](calls/4E.md#s4E97) | [02:6AEF](rom.md#p026AEF) | `_CAbs` | Return | Calculate the magnitude of OP1 + i·OP2 and return it in OP1. |
| [$4E9A](calls/4E.md#s4E9A) | [02:6B19](rom.md#p026B19) | `SquaredMagnitude` | Return | OP1 ← x² + y² for x in OP1 and y in OP2. The code squares twice through $0D1B, adds with RST $30, then masks the OP1 tag with $E0. Complex magnitude calls this at 02:6AF3 after preparing its operands. The helper alone does not perform the final square root. |
| [$4E9D](calls/4E.md#s4E9D) | [02:6B2C](rom.md#p026B2C) | `_CSqRoot` | Return | Take the complex square root of OP1 + i·OP2. |
| [$4EA0](calls/4E.md#s4EA0) | [02:6B72](rom.md#p026B72) | `_CLN` | Return | Calculate the complex natural logarithm of OP1 + i·OP2. |
| [$4EA3](calls/4E.md#s4EA3) | [02:6B8F](rom.md#p026B8F) | `_CLog` | Return | Calculate the complex base-ten logarithm of OP1 + i·OP2. |
| [$4EA6](calls/4E.md#s4EA6) | [02:6BB0](rom.md#p026BB0) | `_CTenX` | Return | Raise ten to the complex power OP1 + i·OP2. |
| [$4EA9](calls/4E.md#s4EA9) | [02:6BC5](rom.md#p026BC5) | `_CEtoX` | Return | Raise e to the complex power OP1 + i·OP2. |
| [$4EAC](calls/4E.md#s4EAC) | [02:6BE3](rom.md#p026BE3) | `_CXrootY` | Return | Calculate the complex xth root of y using the stacked and register operands. |
| [$4EAF](calls/4E.md#s4EAF) | [02:6BF0](rom.md#p026BF0) | `ComplexPowerContinuation` | Return | Pops AF before preparing operands. Tests IY+30 bit 1 for a reciprocal step, stages a zero imaginary component and joins the complex-power path at 02:6C04. Its entry stack consumption makes an ordinary public-call fixture unsuitable. With a prepared stack word, equal real operands 1, 2 and 3 returned complex 1, 4 and approximately 27 with zero imaginary parts. FPS fell by 18 bytes. |
| [$4EB2](calls/4E.md#s4EB2) | [02:6C04](rom.md#p026C04) | `_CYtoX` | Return | Calculate y raised to the power x using the stacked and register complex operands. |
| [$4EB5](calls/4E.md#s4EB5) | [02:6C37](rom.md#p026C37) | `_Conj` | Return | Take the complex conjugate by reversing the sign of the imaginary part. |
| [$4EB8](calls/4E.md#s4EB8) | [02:6C3C](rom.md#p026C3C) | `_CMltByReal` | Return | Multiply both components of OP1 + i·OP2 by the real in OP3. |
| [$4EBB](calls/4E.md#s4EBB) | [02:6C54](rom.md#p026C54) | `_CDivByReal` | Return | Divide both components of OP1 + i·OP2 by the real in OP3. |
| [$4EBE](calls/4E.md#s4EBE) | [02:6C65](rom.md#p026C65) | `_CTrunc` | Return | Truncate the real and imaginary components separately. |
| [$4EC1](calls/4E.md#s4EC1) | [02:6C77](rom.md#p026C77) | `_CFrac` | Return | Extract the fractional part of each component of a complex number. |
| [$4EC4](calls/4E.md#s4EC4) | [02:6C85](rom.md#p026C85) | `_CIntgr` | Return | Apply the calculator’s integer function to each component of a complex number. |
| [$4EC7](calls/4E.md#s4EC7) | [1C:4008](rom.md#p1C4008) | `SendHeaderPacket` | Return | Send a variable header describing the type, size and name of the object to transfer. |
| [$4ECA](calls/4E.md#s4ECA) | [1C:406B](rom.md#p1C406B) | `CancelTransmission` | Return | Send a cancellation packet with the reason supplied in A. |
| [$4ECD](calls/4E.md#s4ECD) | [1C:4073](rom.md#p1C4073) | `SendScreenContents` | Return | Acknowledge a screen request and send the 768 LCD bytes with their checksum. |
| [$4ED0](calls/4E.md#s4ED0) | [1C:40C5](rom.md#p1C40C5) | `SendRAMVarData` | Return | Send a variable’s data from RAM as a DATA packet with a checksum. |
| [$4ED3](calls/4E.md#s4ED3) | [1C:40D1](rom.md#p1C40D1) | `SendRAMCmd` | Return | Send a link command with its payload in RAM. |
| [$4ED6](calls/4E.md#s4ED6) | [1C:4131](rom.md#p1C4131) | `SendPacket` | Return | Send a packet with a header, payload and checksum. |
| [$4ED9](calls/4E.md#s4ED9) | [1C:4170](rom.md#p1C4170) | `ReceiveAck` | Return | Read the peer’s acknowledgment packet. |
| [$4EDC](calls/4E.md#s4EDC) | [1C:4193](rom.md#p1C4193) | `Send4BytePacket` | Return | Send a four-byte command header and wait for the peer’s response. |
| [$4EDF](calls/4E.md#s4EDF) | [1C:41A4](rom.md#p1C41A4) | `SendDataByte` | Return | Send the byte in C and add it to the running 16-bit checksum. |
| [$4EE2](calls/4E.md#s4EE2) | [1C:41BC](rom.md#p1C41BC) | `Send4Bytes` | Return | Send the four bytes of the current packet header and reset the checksum. |
| [$4EE5](calls/4E.md#s4EE5) | [1C:4206](rom.md#p1C4206) | `_SendAByte` | Return | Transmit the byte in A over the two-wire link. |
| [$4EE8](calls/4E.md#s4EE8) | [1C:4207](rom.md#p1C4207) | `SendCByte` | Return | Transmit the byte in C over the two-wire link. |
| [$4EEB](calls/4E.md#s4EEB) | [1C:424E](rom.md#p1C424E) | `GetSmallPacket` | Return | Read a short payload and its checksum after the header has been received. |
| [$4EEE](calls/4E.md#s4EEE) | [1C:425A](rom.md#p1C425A) | `GetDataPacket` | Return | Receive a DATA packet into the buffer at DE and check its checksum. |
| [$4EF1](calls/4E.md#s4EF1) | [1C:42F4](rom.md#p1C42F4) | `SendAck` | Return | Send an acknowledgment and restore the previous header. |
| [$4EF4](calls/4E.md#s4EF4) | [1C:4331](rom.md#p1C4331) | `Get4Bytes` | Return | Receive a full four-byte link header into $8674. |
| [$4EF7](calls/4E.md#s4EF7) | [1C:4334](rom.md#p1C4334) | `Get3Bytes` | Return | Complete a link header using the device ID in A followed by three bytes from the wire. |
| [$4EFA](calls/4E.md#s4EFA) | [1C:4395](rom.md#p1C4395) | `_Rec1stByte` | Return | Read the first byte of a link transmission into A and C. |
| [$4EFD](calls/4E.md#s4EFD) | [1C:439C](rom.md#p1C439C) | `_Rec1stByteNC` | Return | Read the first link byte through the alternate entry and return it in A and C. |

<a id="q4F"></a>
## $4Fxx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$4F00](calls/4F.md#s4F00) | [1C:43C7](rom.md#p1C43C7) | `ContinueGetByte` | Return | Finish receiving one byte after the first sample of the link lines is already in A. Return the assembled byte in A and C. |
| [$4F03](calls/4F.md#s4F03) | [1C:443A](rom.md#p1C443A) | `_RecAByteIO` | Return | Sample the link lines and receive a complete byte into A and C. |
| [$4F06](calls/4F.md#s4F06) | [1C:47AB](rom.md#p1C47AB) | `ReceiveVar` | Return | Accept an incoming variable, exchange transfer acknowledgments and store the value on the calculator. |
| [$4F09](calls/4F.md#s4F09) | [1C:4953](rom.md#p1C4953) | `ReceiveVarData2` | Return | Receive data for a variable that already exists and replace its value. |
| [$4F0C](calls/4F.md#s4F0C) | [1C:49A3](rom.md#p1C49A3) | `ReceiveVarData` | Return | Receive variable data and create the destination when needed. |
| [$4F0F](calls/4F.md#s4F0F) | [07:73AF](rom.md#p0773AF) | `_SrchVLstUp` | Return | Search upward in the variable list from the name in OP1. |
| [$4F12](calls/4F.md#s4F12) | [07:7507](rom.md#p077507) | `_SrchVLstDn` | Return | Search downward in the variable list from the name in OP1. |
| [$4F15](calls/4F.md#s4F15) | [1C:5A2B](rom.md#p1C5A2B) | `SendVariable` | Return | Send the requested variable, or send a rejection if its name cannot be found. |
| [$4F18](calls/4F.md#s4F18) | [1C:63AB](rom.md#p1C63AB) | `Get4BytesCursor` | Return | Read the four-byte packet header on the cursor-handling path and return the command in A. |
| [$4F1B](calls/4F.md#s4F1B) | [1C:63B8](rom.md#p1C63B8) | `Get4BytesNC` | Return | Read the four-byte packet header through the alternate entry and return the command in A. |
| [$4F1E](calls/4F.md#s4F1E) | [1C:63F7](rom.md#p1C63F7) | `CompactReceivedElements` | Return | Gets a symbol and its leading count, advances past the two-byte count and calls $4F27 once per element. Each conversion consumes ten bytes and produces nine. The final pointer difference supplies the deletion length for DelMem. Called by GetVarCmd. |
| [$4F21](calls/4F.md#s4F21) | [1C:644B](rom.md#p1C644B) | `SendDirectoryContents` | Transfer | Send free RAM and the directory of variables and applications. After the final acknowledgment, transfer control to the monitor. |
| [$4F24](calls/4F.md#s4F24) | [1C:4319](rom.md#p1C4319) | `SendReadyPacket` | Return | Send the ready command and read the peer’s acknowledgment. |
| [$4F27](calls/4F.md#s4F27) | [1C:6413](rom.md#p1C6413) | `RepackTenBytes` | Return | Read ten bytes at HL, copy the first, add $80 modulo 256 to the second, omit the third and copy the remaining seven to DE. $4009 reads the intervening word. Ends at the seven-LDI tail. |
| [$4F2A](calls/4F.md#s4F2A) | [1C:66A1](rom.md#p1C66A1) | `ConditionalLinkTransfer` | Return | Calls a bank gate and returns immediately on NZ. The alternate path writes $73 to the packet header, sets a $0100 word at ioData, reads paged bytes and reaches the transfer path. This is active code despite the WikiTI grouping with empty entries. No peer transfer was asserted. |
| [$4F2D](calls/4F.md#s4F2D) | [1C:66D6](rom.md#p1C66D6) | `TransferFieldSequence` | Checkpoint | Starts with the certificate location and reads field sizes through boot routines. Computes a span before entering the link-transfer path. Exact packet semantics require a connected peer. Before calling the link helper on this image, stages $73 as device ID, $E8 as length and $25 as type. |
| [$4F30](calls/4F.md#s4F30) | [1C:6861](rom.md#p1C6861) | `SendApplication` | [Full send](applications.md#sends) | Send the Flash application starting on page A to another calculator in 128-byte blocks. |
| [$4F33](calls/4F.md#s4F33) | [1C:697E](rom.md#p1C697E) | `SendOSHeader` | Return | Send the 256-byte OS header and exchange acknowledgments. |
| [$4F36](calls/4F.md#s4F36) | [1C:69F0](rom.md#p1C69F0) | `SendOSPage` | [Full send](applications.md#sends) | Send the OS page in A as 64 blocks of 256 bytes each. |
| [$4F39](calls/4F.md#s4F39) | [1C:6A9F](rom.md#p1C6A9F) | `SendOS` | [Full send](applications.md#sends) | Send the operating system over the link, including its header and final record, and wait for the receiver to acknowledge the end of transmission. |
| [$4F3C](calls/4F.md#s4F3C) | [1C:6968](rom.md#p1C6968) | `FlashWriteDisable` | Return | Turn off Flash writes and preserve the caller’s main registers. |
| [$4F3F](calls/4F.md#s4F3F) | [1C:40D3](rom.md#p1C40D3) | `SendCmd` | Return | Send a link command with a payload and checksum. |
| [$4F42](calls/4F.md#s4F42) | [1C:6989](rom.md#p1C6989) | `StageOSPacket` | Return | Called on the SendOS path. Starts a buffer at $8000 with bytes $02 and $0D and copies 254 bytes after them from logical page $7A at $4100. Later code handles link acknowledgements. A GrayLink peer accepted this block. The data frame and sum matched the prefix and all 254 ROM bytes. |
| [$4F45](calls/4F.md#s4F45) | [18:7F35](rom.md#p187F35) | `_Disp` | Return | Prepare the display for output, enabling scrolling on the tested path. |
| [$4F48](calls/4F.md#s4F48) | [1C:6BF6](rom.md#p1C6BF6) | `SendGetKeyPress` | Return | Send a keypress command with the key code in A. |
| [$4F4B](calls/4F.md#s4F4B) | [1C:6B88](rom.md#p1C6B88) | `RejectCommand` | Return | Check the link state when rejecting a command. |
| [$4F4E](calls/4F.md#s4F4E) | [1C:6B5F](rom.md#p1C6B5F) | `CheckLinkLines` | Return | Poll the link lines and compare their state with A. |
| [$4F51](calls/4F.md#s4F51) | [1B:768C](rom.md#p1B768C) | `GetHookByte` | Return | Read the hook marker and prepare the address of the following byte as the callback entry. Z indicates a valid $83 marker. |
| [$4F54](calls/4F.md#s4F54) | [00:1944](rom.md#p001944) | `GetBytePaged` | Return | Fetch the byte at HL from another page into B and return the previous page in C. |
| [$4F57](calls/4F.md#s4F57) | [1B:76A8](rom.md#p1B76A8) | `_cursorhook` | Return | Dispatch the cursor hook or disable it if its page is invalid. |
| [$4F5A](calls/4F.md#s4F5A) | [1B:76EC](rom.md#p1B76EC) | `TryLibraryHook` | Return | Pass the Library descriptor to $4F51. Its comparison with $83 controls transfer to the shared hook dispatch path. An invalid descriptor disables the hook. Only the invalid path has a dedicated test. |
| [$4F5D](calls/4F.md#s4F5D) | [1B:76FB](rom.md#p1B76FB) | `TryRawKeyHook` | Return | Pass the RawKey descriptor to $4F51. Its comparison with $83 controls transfer to the shared hook dispatch path. An invalid descriptor disables the hook. Only the invalid path has a dedicated test. |
| [$4F60](calls/4F.md#s4F60) | [1B:78B7](rom.md#p1B78B7) | `EnableCursorHook` | Return | Register the Cursor hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F63](calls/4F.md#s4F63) | [1B:788B](rom.md#p1B788B) | `EnableLibraryHook` | Return | Register the Library hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F66](calls/4F.md#s4F66) | [1B:78C2](rom.md#p1B78C2) | `EnableRawKeyHook` | Return | Register the raw key hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F69](calls/4F.md#s4F69) | [1B:76B5](rom.md#p1B76B5) | `_ClrCursorHook` | Return | Disable the Cursor hook so the OS stops calling it when the event occurs. |
| [$4F6C](calls/4F.md#s4F6C) | [1B:76F6](rom.md#p1B76F6) | `ClearLibraryHook` | Return | Clears the enable bit set by the paired Library hook installer. The pointer remains in RAM. |
| [$4F6F](calls/4F.md#s4F6F) | [1B:7753](rom.md#p1B7753) | `_ClrRawKeyHook` | Return | Disable the raw key hook so the OS stops calling it when the event occurs. |
| [$4F72](calls/4F.md#s4F72) | [1B:7988](rom.md#p1B7988) | `ResetHookBytes` | Return | Copy each registered hook’s page number into its saved page field. |
| [$4F75](calls/4F.md#s4F75) | [1B:7997](rom.md#p1B7997) | `AdjustAllHooks` | Return | Update saved hook pages after Flash pages move and invalidate hooks in the removed range. |
| [$4F78](calls/4F.md#s4F78) | [1B:76DA](rom.md#p1B76DA) | `_getkeyhook` | Return | Dispatch the keyboard hook or disable it if its page is invalid. |
| [$4F7B](calls/4F.md#s4F7B) | [1B:78A1](rom.md#p1B78A1) | `EnableGetCSCHook` | Return | Register the GetCSC hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F7E](calls/4F.md#s4F7E) | [1B:76E7](rom.md#p1B76E7) | `_ClrGetKeyHook` | Return | Disable the GetCSC hook so the OS stops calling it when the event occurs. |
| [$4F81](calls/4F.md#s4F81) | [1B:76CB](rom.md#p1B76CB) | `TryLinkActivityHook` | Return | Pass the LinkActivity descriptor to $4F51. Its comparison with $83 controls transfer to the shared hook dispatch path. An invalid descriptor disables the hook. Only the invalid path has a dedicated test. |
| [$4F84](calls/4F.md#s4F84) | [1B:78AC](rom.md#p1B78AC) | `EnableLinkActivityHook` | Return | Register the Link Activity hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F87](calls/4F.md#s4F87) | [1B:76D5](rom.md#p1B76D5) | `ClearLinkActivityHook` | Return | Clears the enable bit set by the paired LinkActivity hook installer. The pointer remains in RAM. |
| [$4F8A](calls/4F.md#s4F8A) | [1C:4277](rom.md#p1C4277) | `ReceiveShortVariableData` | Return | Initializes the destination pointer at $84DB to $867C. A length of 15 or greater at $8676 branches to error handling. Smaller lengths enter the $5092 receive path. No transfer with a peer has been verified. |
| [$4F8D](calls/4F.md#s4F8D) | [1B:7896](rom.md#p1B7896) | `EnableCatalog2Hook` | Return | Register the Catalog2 hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F90](calls/4F.md#s4F90) | [1B:76C6](rom.md#p1B76C6) | `ClearCatalog2Hook` | Return | Clears the enable bit set by the paired Catalog2 hook installer. The pointer remains in RAM. |
| [$4F93](calls/4F.md#s4F93) | [1B:78D8](rom.md#p1B78D8) | `EnableLocalizeHook` | Return | Register the localization hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F96](calls/4F.md#s4F96) | [1B:7775](rom.md#p1B7775) | `ClearLocalizeHook` | Return | Clears the enable bit set by the paired Localize hook installer. The pointer remains in RAM. Also writes $0109 to localLanguage. |
| [$4F99](calls/4F.md#s4F99) | [1B:78CD](rom.md#p1B78CD) | `EnableTokenHook` | Return | Register the Token hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4F9C](calls/4F.md#s4F9C) | [1B:7762](rom.md#p1B7762) | `_ClearTokenHook` | Return | Disable the Token hook so the OS stops calling it when the event occurs. |
| [$4F9F](calls/4F.md#s4F9F) | [05:7450](rom.md#p057450) | `CompareMasked92C5` | Return | Compare ($92C5) AND $FB with ($92C6). HL points at the latter byte on return. A retains the masked value. Z and C reflect equality and unsigned less-than. |
| [$4FA2](calls/4F.md#s4FA2) | [05:71EE](rom.md#p0571EE) | `ComparePlotType2` | Return | Indexes a 17-byte record array at $92C9 using the byte at $92FC. Returns its low nibble in A with Z when the nibble equals 2. Checked indices 0 through 2. |
| [$4FA5](calls/4F.md#s4FA5) | [05:46C1](rom.md#p0546C1) | `EmitDecimalByte` | Return | Sets B=$30, zero-extends A into HL and calls 05:554E. The helper compares against decimal place values, subtracts repeatedly and adds B to each digit. The output destination depends on display state. |
| [$4FA8](calls/4F.md#s4FA8) | [00:1923](rom.md#p001923) | `_Bit_VertSplit` | Return | Test whether the screen is split vertically. |
| [$4FAB](calls/4F.md#s4FAB) | [1B:78E3](rom.md#p1B78E3) | `EnableHomescreenHook` | Return | Register the home screen hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FAE](calls/4F.md#s4FAE) | [1B:778D](rom.md#p1B778D) | `DisableHomescreenHook` | Return | Disable the home screen hook so the OS stops calling it when the event occurs. |
| [$4FB1](calls/4F.md#s4FB1) | [1B:78EE](rom.md#p1B78EE) | `EnableWindowHook` | Return | Register the Window hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FB4](calls/4F.md#s4FB4) | [1B:779F](rom.md#p1B779F) | `ClearWindowHook` | Return | Clears the enable bit set by the paired Window hook installer. The pointer remains in RAM. |
| [$4FB7](calls/4F.md#s4FB7) | [1B:78F9](rom.md#p1B78F9) | `EnableGraphHook` | Return | Register the Graph hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FBA](calls/4F.md#s4FBA) | [1B:77AF](rom.md#p1B77AF) | `ClearGraphHook` | Return | Clears the enable bit set by the paired Graph hook installer. The pointer remains in RAM. |
| [$4FBD](calls/4F.md#s4FBD) | [03:4A97](rom.md#p034A97) | `CommitWindowEdit` | Return | Closes the window editor. In the captured Xmin session the field was unchanged. With bit 5 of $89F5 clear, the branch at 03:4AC5 skips the store, releases the edit gap and preserves −10. |
| [$4FC0](calls/4F.md#s4FC0) | [03:4AFA](rom.md#p034AFA) | `RenderWindowValue` | Return | Loads IX from $9700, tests a field predicate and can call a localization hook. Later branches recall statistics or system values, format numbers and emit window text. The field layout is provisional. |
| [$4FC3](calls/4F.md#s4FC3) | [03:571C](rom.md#p03571C) | `InitializeWindowContext` | [UI return](live.md#monitor) | Open WINDOW and display the graph window settings. AppInit receives 03:5814. With the default window the selected field is Xmin and the TI floating-point value in OP1 is −10. |
| [$4FC6](calls/4F.md#s4FC6) | [00:1F94](rom.md#p001F94) | `_DelVarArc` | Return | Delete a variable using its Symbol Table and data pointers. The RAM case removes both records. |
| [$4FC9](calls/4F.md#s4FC9) | [00:1FC6](rom.md#p001FC6) | `_DelVarNoArc` | Return | Delete a RAM variable and its Symbol Table entry. |
| [$4FCC](calls/4F.md#s4FCC) | [18:4893](rom.md#p184893) | `_SetAllPlots` | Return | Set the low four option bits of all three statistical plot records from B. |
| [$4FCF](calls/4F.md#s4FCF) | [1B:7904](rom.md#p1B7904) | `EnableYEquHook` | Return | Register the Y= editor hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FD2](calls/4F.md#s4FD2) | [1B:77C1](rom.md#p1B77C1) | `ClearYEquHook` | Return | Clears the enable bit set by the paired YEqu hook installer. The pointer remains in RAM. |
| [$4FD5](calls/4F.md#s4FD5) | [06:6ABA](rom.md#p066ABA) | `JForceYEqu` | [UI return](live.md#monitor) | Switch to the Y= editor after resetting the history position and cursor column. |
| [$4FD8](calls/4F.md#s4FD8) | [07:66F0](rom.md#p0766F0) | `_Arc_Unarc` | Return | Sets bit 0 of $8A14 and falls through into $50B9. The bit remained set after both directions of the Q round trip. |
| [$4FDB](calls/4F.md#s4FDB) | [07:65B6](rom.md#p0765B6) | `ArchiveVar` | Return | At 07:65B6, with HL at the Q VAT entry and DE at its data, moved the nine-byte real into a new record in page $0C. The archive test checks the entire record and released RAM. |
| [$4FDE](calls/4F.md#s4FDE) | [07:6695](rom.md#p076695) | `UnarchiveVar` | Return | With A=$0C, DE=$4001 and HL=$FD3D, restored the nine-byte real Q and marked the old record inactive. The archive test checks the exact Flash change. |
| [$4FE1](calls/4F.md#s4FE1) | [1B:5679](rom.md#p1B5679) | `ResDialogKeyOverride` | Return | Clear the pending key controls at $8A18 on the tested path. The source label also appears at $4C18, which changes a different flag. |
| [$4FE4](calls/4F.md#s4FE4) | [1B:790F](rom.md#p1B790F) | `EnableFontHook` | Return | Register the Font hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FE7](calls/4F.md#s4FE7) | [1B:77D2](rom.md#p1B77D2) | `_ClrFontHook` | Return | Disable the Font hook so the OS stops calling it when the event occurs. |
| [$4FEA](calls/4F.md#s4FEA) | [1B:791A](rom.md#p1B791A) | `EnableRegraphHook` | Return | Register the Regraph hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FED](calls/4F.md#s4FED) | [1B:77F4](rom.md#p1B77F4) | `ClearRegraphHook` | Return | Clears the enable bit set by the paired Regraph hook installer. The pointer remains in RAM. |
| [$4FF0](calls/4F.md#s4FF0) | [1B:77E7](rom.md#p1B77E7) | `RunGraphingHook` | Return | Dispatch the graphing hook or disable it if its page is invalid. |
| [$4FF3](calls/4F.md#s4FF3) | [1B:7925](rom.md#p1B7925) | `EnableTraceHook` | Return | Register the Trace hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$4FF6](calls/4F.md#s4FF6) | [1B:77E2](rom.md#p1B77E2) | `ClearTraceHook` | Return | Clears the enable bit set by the paired Trace hook installer. The pointer remains in RAM. |
| [$4FF9](calls/4F.md#s4FF9) | [1B:77D7](rom.md#p1B77D7) | `RunTracerHook` | Return | Dispatch the trace hook or disable it if its page is invalid. |
| [$4FFC](calls/4F.md#s4FFC) | [02:69C1](rom.md#p0269C1) | `EvaluateNumericalDerivative` | Return | Takes an expression from the floating-point stack and a variable name in OP1. Recalls the evaluation point and calls 02:5FD9 with A=$25. For X² the result in OP1 tracks 2X and FPS drops nine bytes. A non-real result branches to ErrDomain. Missing Q unwinds with $8D and empty Y₁ with $89. |
| [$4FFF](calls/4F.md#s4FFF) | [02:69D1](rom.md#p0269D1) | `PolarDerivativeComponents` | Return | Given the radial expression in OP1, reads θ and R. In radians OP1 receives R′ sin θ + R cos θ and OP2 receives R′ cos θ − R sin θ. R′ comes from the expression, R from the stored variable. The degree-mode adjustment remains untested. Missing θ unwinds with $8D. |

<a id="q50"></a>
## $50xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$5002](calls/50.md#s5002) | [01:663C](rom.md#p01663C) | `_JForceGraphNoKey` | [Monitor](live.md#monitor) | Switch to the graph context without supplying a key. |
| [$5005](calls/50.md#s5005) | [01:663E](rom.md#p01663E) | `_JForceGraphKey` | [Monitor](live.md#monitor) | Switch to the graph context with a pending key. |
| [$5008](calls/50.md#s5008) | [00:0876](rom.md#p000876) | `PowerOff` | [Monitor](live.md#monitor) | Put the calculator to sleep when the power flags permit it. ON wakes it and restores keyboard interaction. |
| [$500B](calls/50.md#s500B) | [06:4987](rom.md#p064987) | `GetKeyRetOff` | Return | Read a key through the entry that handles the OFF key. |
| [$500E](calls/50.md#s500E) | [00:1A4F](rom.md#p001A4F) | `FindGroupSym` | Return | Look up a group in the Symbol Table and set carry if absent. |
| [$5011](calls/50.md#s5011) | [00:19CC](rom.md#p0019CC) | `FillBasePageTable` | Return | Build a table that maps Flash pages to their application’s first page. |
| [$5014](calls/50.md#s5014) | [1D:65DC](rom.md#p1D65DC) | `ArcChk` | Return | Recalculate the free space in the Flash archive, accounting for installed applications. |
| [$5017](calls/50.md#s5017) | [1D:6B61](rom.md#p1D6B61) | `_FlashToRam` | Return | Copy a block of Flash into RAM at DE. |
| [$501A](calls/50.md#s501A) | [1C:6E15](rom.md#p1C6E15) | `_LoadDEIndPaged` | Return | Read a little-endian word from B:HL into DE and leave HL pointing at the high byte. |
| [$501D](calls/50.md#s501D) | [00:01E3](rom.md#p0001E3) | `_LoadCIndPaged` | Return | Read one byte from B:HL into C. |
| [$5020](calls/50.md#s5020) | [00:2499](rom.md#p002499) | `_SetupPagedPtr` | Return | Initialize a buffered reader with a source page and address. |
| [$5023](calls/50.md#s5023) | [00:24A8](rom.md#p0024A8) | `_PagedGet` | Return | Return the next byte from the paged reader, refilling its 16-byte buffer when necessary. |
| [$5026](calls/50.md#s5026) | [1B:7930](rom.md#p1B7930) | `EnableParserHook` | Return | Register the Parser hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5029](calls/50.md#s5029) | [1B:7806](rom.md#p1B7806) | `_ClearParserHook` | Return | Disable the Parser hook so the OS stops calling it when the event occurs. |
| [$502C](calls/50.md#s502C) | [1B:793B](rom.md#p1B793B) | `EnableAppChangeHook` | Return | Register the App Change hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$502F](calls/50.md#s502F) | [1B:7818](rom.md#p1B7818) | `_ClearAppChangeHook` | Return | Disable the App Change hook so the OS stops calling it when the event occurs. |
| [$5032](calls/50.md#s5032) | [1B:7946](rom.md#p1B7946) | `EnableGraphicsHook` | Return | Register the Graphics hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5035](calls/50.md#s5035) | [1B:782A](rom.md#p1B782A) | `ClearGraphicsHook` | Return | Clears the enable bit set by the paired Graphics hook installer. The pointer remains in RAM. |
| [$5038](calls/50.md#s5038) | [04:4165](rom.md#p044165) | `PointWithoutHook` | Return | Enters IPoint immediately after the hook check, preserving AF on the stack and then following the same styling, bounds and pixel paths. Compare $47E3. |
| [$503B](calls/50.md#s503B) | [04:4037](rom.md#p044037) | `ILineNoHook` | Return | Draw a line between integer graph coordinates without invoking the line hook. |
| [$503E](calls/50.md#s503E) | [03:5A56](rom.md#p035A56) | `WindowCoordinateCalculation` | Return | Saves caller registers and establishes an IX-relative frame. Calls a graph helper with DE=−27 and uses floating-point stack values, differences and window variables including Xmin. The complete input layout is unknown. With 1,2,3,4 on the floating-point stack the routine removed 36 bytes while preserving AF, BC, DE and HL. |
| [$5041](calls/50.md#s5041) | [07:5595](rom.md#p075595) | `DeleteTempPrograms` | Return | Check the temporary program cleanup flag and handle pending cleanup. |
| [$5044](calls/50.md#s5044) | [1B:7951](rom.md#p1B7951) | `EnableCatalog1Hook` | Return | Register the Catalog1 hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5047](calls/50.md#s5047) | [1B:7843](rom.md#p1B7843) | `ClearCatalog1Hook` | Return | Clears the enable bit set by the paired Catalog1 hook installer. The pointer remains in RAM. |
| [$504A](calls/50.md#s504A) | [1B:795C](rom.md#p1B795C) | `EnableHelpHook` | Return | Register the Help hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$504D](calls/50.md#s504D) | [1B:7855](rom.md#p1B7855) | `ClearHelpHook` | Return | Clears the enable bit set by the paired Help hook installer. The pointer remains in RAM. |
| [$5050](calls/50.md#s5050) | [07:5FD2](rom.md#p075FD2) | `DisplayCatalogEnd` | Return | Restore the CATALOG display and cursor at the end of the list. |
| [$5053](calls/50.md#s5053) | [19:5D0C](rom.md#p195D0C) | `CheckIndexedEntry` | Return | Compares A against the count at $85E2 and returns NC if out of bounds. Otherwise calls $538C and reads an entry at offset 1 + 2×A from the returned HL. The meaning of the entry still needs verification. |
| [$5056](calls/50.md#s5056) | [07:5E2F](rom.md#p075E2F) | `ReadCatalogWord` | Return | Loads the pointer at $85DA and permits two hook paths to modify it. Reads a little-endian word into BC, returns the low byte in A and sets Z only if both bytes are zero. HL points to the low byte. |
| [$5059](calls/50.md#s5059) | [1B:76BA](rom.md#p1B76BA) | `TryCatalog2Hook` | Return | Pass the Catalog2 descriptor to $4F51. Its comparison with $83 controls transfer to the shared hook dispatch path. An invalid descriptor disables the hook. Only the invalid path has a dedicated test. |
| [$505C](calls/50.md#s505C) | [1B:782F](rom.md#p1B782F) | `RunCatalog1Hook` | Return | Dispatch the first catalog hook or disable it if its page is invalid. |
| [$505F](calls/50.md#s505F) | [19:521C](rom.md#p19521C) | `RedrawMenuAtCursor` | Return | Subtracts the top-row byte at $984A from curRow and uses that displacement in the menu selection calculation. Joins the menu redraw code used by $5062. For menus 1 and 2 with the cursor on the top row, the returned HL matches the corresponding menu entry from $5062. The cursor is restored. |
| [$5062](calls/50.md#s5062) | [19:5209](rom.md#p195209) | `PrepareMenuRows` | Return | Selects a top row from the menu identifier at $85DE. Value $20 selects two instead of one. The subsequent path computes display state and calls screen and title helpers. Native comparisons show timing-dependent keyboard state differences. |
| [$5065](calls/50.md#s5065) | [19:52E3](rom.md#p1952E3) | `_DispMenuTitle` | Return | Print the title of the selected menu. |
| [$5068](calls/50.md#s5068) | [19:5C21](rom.md#p195C21) | `ConditionalGraphRestore` | Return | Tests IY+21 bit 3, IY+30 bit 0 and IY+21 bit 4 in order. All clear gives an early Z return. Other paths preserve cursor coordinates or check the recall handler and copy the graph buffer. |
| [$506B](calls/50.md#s506B) | [1B:7967](rom.md#p1B7967) | `EnablecxRedispHook` | Return | Register the cx Redisp hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$506E](calls/50.md#s506E) | [1B:7865](rom.md#p1B7865) | `ClearcxRedispHook` | Return | Clears the enable bit set by the paired cxRedisp hook installer. The pointer remains in RAM. |
| [$5071](calls/50.md#s5071) | [04:61A5](rom.md#p0461A5) | `_BufCpy` | Return | Copy a 768-byte display buffer to the LCD. |
| [$5074](calls/50.md#s5074) | [04:6176](rom.md#p046176) | `_BufClr` | Return | Clear a 768-byte display buffer starting at HL. |
| [$5077](calls/50.md#s5077) | [02:59E0](rom.md#p0259E0) | `UnaryOperandDispatch` | Return | Interior entry of UnOPExec. Saves the opcode in A, checks OP1 type and rejects tag $0E via error $8F. Dispatches on the opcode with separate real and non-real paths. With real OP1 the tested operations are $C0 log base 10, $C1 ten raised to the operand, and $C2 sine in radians. |
| [$507A](calls/50.md#s507A) | [02:5030](rom.md#p025030) | `BinaryOperandDispatch` | Return | Interior entry of BinOPExec. Reads a stack operand into OP3, checks its type and the type in OP1, and rejects $0E through error $8F. Used by list operations as well as the public evaluator. For $D3 and $D4, put the period count in OP1 and the annual percentage rate on FPS. $D3 converts effective to nominal and $D4 nominal to effective. Each consumes one nine-byte stack entry and returns the converted percentage in OP1. |
| [$507D](calls/50.md#s507D) | [1C:6307](rom.md#p1C6307) | `SaveLinkDisplayState` | Return | Clears appTextSave, saves the display shadow, pops the saved BC word into AF and calls 1C:5B50. Used by the variable-receive paths. The final helper’s argument convention needs further testing. With B=1 or 2 and C=2, the helper returns B’s original value in A and sets bit 5 of $8A06. The two tests end at columns 5 and 10 respectively. |
| [$5080](calls/50.md#s5080) | [1C:4855](rom.md#p1C4855) | `DisplayVarInfo` | Return | Display information about a variable and restore the saved cursor row. |
| [$5083](calls/50.md#s5083) | [1B:7972](rom.md#p1B7972) | `EnableMenuHook` | Return | Register the Menu hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$5086](calls/50.md#s5086) | [1B:7877](rom.md#p1B7877) | `_ClearMenuHook` | Return | Disable the Menu hook so the OS stops calling it when the event occurs. |
| [$5089](calls/50.md#s5089) | [06:7E67](rom.md#p067E67) | `GetBCOffsetIX` | Return | Read the byte at IX plus BC into A without changing IX. |
| [$508C](calls/50.md#s508C) | [05:7970](rom.md#p057970) | `ReadIXPlusBC` | Return | Push IX, add BC, fetch A at the resulting address and restore IX. Same operation as $5089 at a distinct ROM location. The 16-bit offset wraps. |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | `_ForceFullScreen` | Return | Leave split-screen mode and request a full-screen redraw. |
| [$5092](calls/50.md#s5092) | [1C:428B](rom.md#p1C428B) | `GetVariableData` | Return | Receive variable data into the saved destination buffer and check its checksum. |
| [$5095](calls/50.md#s5095) | [1D:5240](rom.md#p1D5240) | `FindSwapSector` | Return | Search Flash for the swap sector or an erased sector to use in its place. |
| [$5098](calls/50.md#s5098) | [1D:49D0](rom.md#p1D49D0) | `CopyFlashPage` | Return | Start copying one Flash page to another. |
| [$509B](calls/50.md#s509B) | [1D:4A37](rom.md#p1D4A37) | `_FindAppNumPages` | Return | Read the number of pages occupied by a Flash application into C. An erased page returns zero. |
| [$509E](calls/50.md#s509E) | [00:2472](rom.md#p002472) | `HLMinus5` | Return | Subtract five from HL. |
| [$50A1](calls/50.md#s50A1) | [1C:4135](rom.md#p1C4135) | `SendArcPacket` | Return | Send a packet on the archive transfer path with its length and checksum. |
| [$50A4](calls/50.md#s50A4) | [04:45A5](rom.md#p0445A5) | `ForceGraphKeypress` | Return | Process a supplied key in the graph context. |
| [$50A7](calls/50.md#s50A7) | [04:452C](rom.md#p04452C) | `ImmediateReturn` | Return | The first opcode is RET. The body performs no work on OS 1.16. This conclusion concerns the target itself. The dispatcher still has its own bank and stack operations. |
| [$50AA](calls/50.md#s50AA) | [06:559F](rom.md#p06559F) | `_FormBase` | Return | Format a number for display in the chosen base and field width. |
| [$50AD](calls/50.md#s50AD) | [06:55C5](rom.md#p0655C5) | `FormatBaseContinuation` | Return | Requires an existing IX frame from FormBase. Stores A at IX−20. On the zero path reads IX−21, calls 06:58EA, resets SP to IX and restores the prior IX. The nonzero path enters formatting logic. |
| [$50B0](calls/50.md#s50B0) | [1C:7212](rom.md#p1C7212) | `IsFragmented` | Return | Check the application area for gaps between occupied pages. |
| [$50B3](calls/50.md#s50B3) | [00:0AF6](rom.md#p000AF6) | `_Chk_Batt_Low` | Return | Check the battery level and update the low-battery flag. |
| [$50B6](calls/50.md#s50B6) | [00:0AF3](rom.md#p000AF3) | `DelayedBatteryCheck` | Return | Performs 10,000 read/write iterations at $8000 before falling into $50B3. The delay preserves the byte and leaves BC zero. The observed battery status is specific to TilEm. |
| [$50B9](calls/50.md#s50B9) | [07:66F4](rom.md#p0766F4) | `Arc_Unarc2` | Return | Looks up the symbol in OP1. A zero VAT page branches to the archive call at 07:671A. A nonzero page takes the recall path at 07:6712 for real Q. Unlike entry $4FD8, it leaves a clear $8A14 bit 0 clear in both tests. |
| [$50BC](calls/50.md#s50BC) | [07:597E](rom.md#p07597E) | `GetAppBasePage` | Return | Return the application base page from the page table indexed by A. |
| [$50BF](calls/50.md#s50BF) | [00:0BA9](rom.md#p000BA9) | `_SetExSpeed` | Return | Request a change in execution speed. The standard TI-83 Plus retained A for both requests. |
| [$50C2](calls/50.md#s50C2) | [07:5A51](rom.md#p075A51) | `RestorePromptDisplayState` | Return | Restore the screen context after a prompt, including the cursor and eight bytes of edit pointers. Call the restored cxSizeWind vector at $8597 with both operand registers saved on the stack. The callback changed the first byte of OP1 and the last byte of OP2. All 22 bytes were back in place on return. The same routine also merges saved text and shift flags from $85C2 and $85C3. |
| [$50C5](calls/50.md#s50C5) | [19:72C7](rom.md#p1972C7) | `GroupAllVars` | [UI return](live.md#monitor) | Open the group creation interface to copy selected variables into a named group. |
| [$50C8](calls/50.md#s50C8) | [19:7299](rom.md#p197299) | `UngroupVar` | Return | Look up the named group before extracting its variables. |
| [$50CB](calls/50.md#s50CB) | [1D:76C6](rom.md#p1D76C6) | `PrepareFlashOperation` | [Link error](live.md#disconnected) | Start a link operation with the option in C, a buffer at $8000 and length $0100. Save C at $8437, clear $843B and errNo, and install a temporary error handler. With no sender the link error $9F becomes status $23 in A and errNo. The successful Flash operation remains unverified. |
| [$50CE](calls/50.md#s50CE) | [1B:797D](rom.md#p1B797D) | `EnableSilentLinkHook` | Return | Register the Silent Link hook. A supplies the Flash page and HL points to the $83 marker before the callback. |
| [$50D1](calls/50.md#s50D1) | [1B:7886](rom.md#p1B7886) | `ResSilentLink` | Return | Clear the silent link flag. |
| [$50D4](calls/50.md#s50D4) | [1A:636D](rom.md#p1A636D) | `_TwoVarSet` | Return | Compute statistics for two sets of observations. |
| [$50D7](calls/50.md#s50D7) | [18:6E69](rom.md#p186E69) | `DispatchParserTable` | [Program result](live.md#programs) | Dispatch a TI-BASIC command, including Disp and the first stage of Z-Test. Selects a word table at 18:46BA for C=2 or 18:6EDD for C=3. Otherwise selects 18:4000 and sets C=1. After the optional hook the code indexes by twice the original A and calls the selected handler via JP (HL). The tested indices are 1 and 2 for C=1 or 3, and $93 and $94 for C=2. Do not assume every index from zero is a valid pointer. |
| [$50DA](calls/50.md#s50DA) | [18:6FE2](rom.md#p186FE2) | `DispatchParserSubtable` | [Program result](live.md#programs) | Run the next stage of a parsed command. For Z-Test this dispatch passes the argument count to the statistics handler. With the hook disabled, reads a pointer from 18:4E2A + 2×A. Reloads A from $9661 before JP (HL). The first 21 entries were tested through the jump, including repeated destinations. The code has no explicit range check here. |
| [$50DD](calls/50.md#s50DD) | [07:766F](rom.md#p07766F) | `_GetSysInfo` | Return | Assemble the nine-byte system information record. |
| [$50E0](calls/50.md#s50E0) | [00:2513](rom.md#p002513) | `_NZIf83Plus` | Return | Test the hardware model and return NZ on the TI-83 Plus. |
| [$50E3](calls/50.md#s50E3) | [1D:79A4](rom.md#p1D79A4) | `LinkStatus` | Return | Check whether the link is idle. |
| [$50E6](calls/50.md#s50E6) | [1D:7C9C](rom.md#p1D7C9C) | `BranchOnVariableRequest` | Return | Stores HL at $8437. With A=0 reads ($8439) and returns carry if its high byte is below $80. With nonzero A uses D bit 0 to update $8689 bit 7 and calls the symbol lookup path. |
| [$50E9](calls/50.md#s50E9) | [1C:707F](rom.md#p1C707F) | `KeyboardGetKey` | Return | Check for a key from the external keyboard. The idle link returned zero. |

<a id="q80"></a>
## $80xx

| Selector | ROM | Name | Result | Purpose |
|---|---|---|---|---|
| [$8018](calls/80.md#s8018) | [1F:64A1](rom.md#p1F64A1) | `MD5Final` | Return | Finish an MD5 calculation and produce the message digest. |
| [$801B](calls/80.md#s801B) | [1F:664B](rom.md#p1F664B) | `RSAValidate` | Return | Perform the boot code’s RSA validation calculation. |
| [$801E](calls/80.md#s801E) | [1F:6A1C](rom.md#p1F6A1C) | `BigNumCompare` | Return | Compare two length-prefixed integers at DE and HL. |
| [$8021](calls/80.md#s8021) | [1F:4BDB](rom.md#p1F4BDB) | `WriteAByte` | [Archive return](live.md#archive) | Write byte B to the Flash address in A:DE. The archive manager uses this to update the status of a stored variable. |
| [$8024](calls/80.md#s8024) | [1F:4B6F](rom.md#p1F4B6F) | `EraseFlash` | [GarbageCollect](live.md#collect) | Erase Flash storage. During garbage collection TI-OS uses this to reclaim space occupied by deleted archive records. |
| [$8027](calls/80.md#s8027) | [1F:4C90](rom.md#p1F4C90) | `FindFirstCertificateField` | Return | Locate the first field in the calculator certificate. |
| [$802A](calls/80.md#s802A) | [1F:4CDE](rom.md#p1F4CDE) | `ZeroToCertificate` | Checkpoint | Prepare to write zero to a certificate location. |
| [$802D](calls/80.md#s802D) | [1F:4C7F](rom.md#p1F4C7F) | `GetCertificateEnd` | Return | Locate the end of the calculator certificate. |
| [$8030](calls/80.md#s8030) | [1F:4DC1](rom.md#p1F4DC1) | `FindGroupedField` | Return | Find a field within a group and return its payload address and size. |
| [$8033](calls/80.md#s8033) | [1F:47BE](rom.md#p1F47BE) | `WowWhatAnIncrediblyUsefulBCall` | Return | Return immediately without changing the main registers. |
| [$8036](calls/80.md#s8036) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Return | The first opcode is RET. The body performs no work on OS 1.16. This conclusion concerns the target itself. The dispatcher still has its own bank and stack operations. |
| [$8039](calls/80.md#s8039) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Return | The first opcode is RET. The body performs no work on OS 1.16. This conclusion concerns the target itself. The dispatcher still has its own bank and stack operations. |
| [$803C](calls/80.md#s803C) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Return | The first opcode is RET. The body performs no work on OS 1.16. This conclusion concerns the target itself. The dispatcher still has its own bank and stack operations. |
| [$803F](calls/80.md#s803F) | [1F:47BE](rom.md#p1F47BE) | `ImmediateReturn` | Return | The first opcode is RET. The body performs no work on OS 1.16. This conclusion concerns the target itself. The dispatcher still has its own bank and stack operations. |
| [$8042](calls/80.md#s8042) | [1F:68E0](rom.md#p1F68E0) | `Mult8By8` | Return | Multiply A by E and return the product in HL. |
| [$8045](calls/80.md#s8045) | [1F:68E2](rom.md#p1F68E2) | `Mult16By8` | Return | Multiply DE by A and return the low word in HL. |
| [$8048](calls/80.md#s8048) | [1F:69CD](rom.md#p1F69CD) | `Div16By8` | Return | Divide a 16-bit dividend by an eight-bit divisor, returning the quotient in DE and the remainder in HL. |
| [$804B](calls/80.md#s804B) | [1F:69CF](rom.md#p1F69CF) | `Divide16By16` | Return | Divide two unsigned 16-bit integers, returning the quotient in DE and the remainder in HL. |
| [$804E](calls/80.md#s804E) | [1F:486C](rom.md#p1F486C) | `InspectBootFields` | Checkpoint | Preserves HL, DE and BC on entry, calls a boot predicate and follows a path through certificate location and field-reading routines. The exact high-level decision is unverified. The first field query in the predicate used DE=$0A00 at HL=$6000. |
| [$8051](calls/80.md#s8051) | [1F:47BF](rom.md#p1F47BF) | `LoadAIndPaged` | Return | Read a byte from Flash page A at HL into A. |
| [$8054](calls/80.md#s8054) | [1F:47D7](rom.md#p1F47D7) | `FlashToRAM2` | Return | Copy BC bytes from Flash at A:HL into RAM. |
| [$8057](calls/80.md#s8057) | [1F:4C70](rom.md#p1F4C70) | `GetCertificateStart` | Return | Locate the start of the active certificate. |
| [$805A](calls/80.md#s805A) | [1F:4CE7](rom.md#p1F4CE7) | `GetFieldSize` | Return | Decode a field’s length into BC and advance HL over the length descriptor. |
| [$805D](calls/80.md#s805D) | [1F:4D32](rom.md#p1F4D32) | `FindSubField` | Return | Search for a nested field and return the address of its header. |
| [$8060](calls/80.md#s8060) | [1F:4D76](rom.md#p1F4D76) | `EraseCertificateSector` | Return | Check whether to erase the certificate sector. Only the no-erase path was tested. |
| [$8063](calls/80.md#s8063) | [1F:4ABC](rom.md#p1F4ABC) | `CheckHeaderKey` | Return | Check the identifying field of a header and report a missing tag. |
| [$8066](calls/80.md#s8066) | [1F:4EDD](rom.md#p1F4EDD) | `FindNestedField0310` | Return | Saves BC, DE and IX and supplies $0310 to the field search at 1F:4C90. The not-found branch skips subsequent subfield processing. Called by $8069. |
| [$8069](calls/80.md#s8069) | [1F:4E37](rom.md#p1F4E37) | `InspectField0300` | Return | Saves DE, HL and BC, initializes IX=0 and selects page $1E with a $0300 field identifier. The subsequent code includes a call to $8066. |
| [$806C](calls/80.md#s806C) | [1F:7509](rom.md#p1F7509) | `Load_LFontV2` | Return | Load a large-font glyph from the boot font table using a byte offset. |
| [$806F](calls/80.md#s806F) | [1F:7509](rom.md#p1F7509) | `Load_LFontV` | Return | Build a large-font character record from the boot font table. |
| [$8072](calls/80.md#s8072) | [1F:5B48](rom.md#p1F5B48) | `ReceiveOS` | [Link error](live.md#disconnected) | Check the battery and begin receiving calculator software. A receive error displays instructions to turn the calculator off and on again. |
| [$8075](calls/80.md#s8075) | [1F:4F74](rom.md#p1F4F74) | `FindOSHeaderSubField` | Return | Find a field in the OS header and return its header address. |
| [$8078](calls/80.md#s8078) | [1F:4C88](rom.md#p1F4C88) | `FindNextCertificateField` | Return | Skip the current certificate field and search for the next matching field. |
| [$807B](calls/80.md#s807B) | [1F:59FE](rom.md#p1F59FE) | `GetByteOrBoot` | Return | Receive a link byte into A and C on the boot path. |
| [$807E](calls/80.md#s807E) | [1F:435B](rom.md#p1F435B) | `GetCalcSerial` | Return | Look up the calculator serial number in the certificate. The debugger image has no active certificate. |
| [$8081](calls/80.md#s8081) | [1F:5D05](rom.md#p1F5D05) | `ReceiveOSContinuation` | Checkpoint | Internal path reached by ReceiveOS. Locates the certificate area, reads from page $1E and branches on a zero byte before loading a word from $867D. Requires transfer state. No successful update is asserted. The debugger fixture returned $FF on the initial read. TilEm reports reads from a protected sector, so this result is emulator-specific. |
| [$8084](calls/80.md#s8084) | [1F:4B63](rom.md#p1F4B63) | `EraseFlashPage` | Return | Check the requested Flash page before preparing an erase. |
| [$8087](calls/80.md#s8087) | [1F:4BE2](rom.md#p1F4BE2) | `WriteFlashUnsafe` | [Archive return](live.md#archive) | Copy BC bytes from RAM at HL to Flash at A:DE. The archive manager uses this for the length, variable descriptor and value. |
| [$808A](calls/80.md#s808A) | [1F:4419](rom.md#p1F4419) | `DispBootVer` | Return | Print the boot version on the display. |
| [$808D](calls/80.md#s808D) | [1F:642A](rom.md#p1F642A) | `MD5Init` | Return | Initialize the MD5 calculation and clear the message length. |
| [$8090](calls/80.md#s8090) | [1F:6444](rom.md#p1F6444) | `MD5Update` | Return | Feed a block of message bytes into the MD5 calculation. |
| [$8093](calls/80.md#s8093) | [1F:5183](rom.md#p1F5183) | `MarkOSInvalid` | Checkpoint | Begin updating the OS status to invalid. The test stops before writing Flash. |
| [$8096](calls/80.md#s8096) | [1F:4A8C](rom.md#p1F4A8C) | `ReadOSHeaderField8010` | Return | Uses HL=$4000 and DE=$8010 for an OS-header subfield lookup. Later paths query the field size and copy from Flash. Called by the application key setup path. Pages 0 and 1 both returned NZ. They left HL at $42BF and $44B5 respectively, preserving DE and BC. |
| [$8099](calls/80.md#s8099) | [1F:516B](rom.md#p1F516B) | `MarkOSValid` | Checkpoint | Begin updating the OS status to valid. The test stops before writing Flash. |
| [$809C](calls/80.md#s809C) | [1F:5240](rom.md#p1F5240) | `CheckOSValidated` | Return | Read the OS validation status from the certificate. |
| [$809F](calls/80.md#s809F) | [1F:52E1](rom.md#p1F52E1) | `SetupAppPubKey` | Return | Load the public key used for application verification. |
| [$80A2](calls/80.md#s80A2) | [1F:6A75](rom.md#p1F6A75) | `SigModR` | Return | Perform the modular arithmetic step of signature verification. |
| [$80A5](calls/80.md#s80A5) | [1F:6A8F](rom.md#p1F6A8F) | `TransformHash` | Checkpoint | Prepare the message digest for the boot code’s signature check. |
| [$80A8](calls/80.md#s80A8) | [1F:524D](rom.md#p1F524D) | `IsAppFreeware` | Return | Test whether the application identifier matches the freeware designation. |
| [$80AB](calls/80.md#s80AB) | [1F:4F66](rom.md#p1F4F66) | `FindAppHeaderSubField` | Return | Find a nested field in an application header. |
| [$80AE](calls/80.md#s80AE) | [1F:531B](rom.md#p1F531B) | `ProcessBootFieldRange` | Checkpoint | Saves DE and BC and calls 1F:642A. Subsequent code performs field lookup and invokes digest routines. The purpose of the returned status is unresolved. At the first $0A20 lookup the MD5 initialization vector and zero bit count were present in RAM. |
| [$80B1](calls/80.md#s80B1) | [1F:68F5](rom.md#p1F68F5) | `Div32By16` | Return | Divide the unsigned 32-bit number in OP1 by DE and store the quotient in OP1. |
| [$80B4](calls/80.md#s80B4) | [1F:4D95](rom.md#p1F4D95) | `ScanTaggedFields` | Return | Reads a paged byte and compares it to D. When equal, compares the upper nibble of the next byte to E. A nonmatching subtag invokes a size helper to advance. A match returns HL at the first byte and sets Z. |
| [$80B7](calls/80.md#s80B7) | [1F:4670](rom.md#p1F4670) | `GetBootVer` | Return | Return the boot major and minor version numbers in A and B. |
| [$80BA](calls/80.md#s80BA) | [1F:4675](rom.md#p1F4675) | `GetHWVer` | Return | Report the hardware revision in A. |
| [$80BD](calls/80.md#s80BD) | [1F:5A89](rom.md#p1F5A89) | `XorA` | Return | Clear the accumulator with XOR A. |
| [$80C0](calls/80.md#s80C0) | [1F:6654](rom.md#p1F6654) | `bignumpowermod17` | Return | Compute a modular power with exponent 17. |
| [$80C3](calls/80.md#s80C3) | [1F:5FFA](rom.md#p1F5FFA) | `ProdNrPart1` | Return | Reads two bytes at 1F:6001 in big-endian order into DE, leaving HL on the second byte. The meaning of the word is unresolved. |
| [$80C6](calls/80.md#s80C6) | [1F:4BD6](rom.md#p1F4BD6) | `WriteAByteSafe` | Return | Check the destination page before a single-byte Flash write. |
| [$80C9](calls/80.md#s80C9) | [1F:4BCF](rom.md#p1F4BCF) | `WriteFlash` | Return | Check the destination page before writing a block to Flash. |
| [$80CC](calls/80.md#s80CC) | [1F:53AC](rom.md#p1F53AC) | `SetupDateStampPubKey` | Return | Load the public key used for date stamp verification. |
| [$80CF](calls/80.md#s80CF) | [1F:4678](rom.md#p1F4678) | `SetFlashLowerBound` | Return | Check a proposed lower bound for the Flash area against the allowed range. |
| [$80D2](calls/80.md#s80D2) | [1F:55AE](rom.md#p1F55AE) | `LowBatteryBoot` | [Shutdown](live.md#battery) | Display a battery replacement warning during boot, wait for a key or 100 scans, then power off. |
