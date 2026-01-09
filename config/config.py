"""API网关基础地址"""
#生产环境
PROD_HOST = "https://pay-gate-hk-prod.checus.com/aggregate-pay/api/gateway"

#测试环境
SIM_HOST = "https://p-gate-sim.checus.com/aggregate-pay/api/gateway"

#UAT环境
UAT_HOST = "https://p-gate-uat.checus.com/aggregate-pay/api/gateway"


"""订单支付API路径"""
orderAndPay = "orderAndPay"

"""出款API路径"""
payout = "paymentOrderPay"





"""API网关版本"""
version = "1.4"


"""API网关密钥版本"""
keyVersion = "1"


"""商户基础配置列表"""
MERCHANTS = {
    "merchant-1": {
        "name": "leo-test1(PROD)",
        "appId": "68f1bc23a937400199be783576631999",
        "merchantKey": "MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQCShXGEOw2qz7KKYNSXD7yHORVcAfZx1yowawT1UXO3LqTxALooFmv/JCrclxlFZAHYk6HeFqkWJ1oyW3ES2yim+Ns49vWjC0ldrYJ8nf/vhmRzy2rBGgwJN/wo6GvfiLl4xqXLSYihNDhGelcK5ad8F6e3cQqhiQWUXv4HwWloiZyl27sYSfHkiDzx0cfN5CdNm/0jY/112hm0MXqwau7jmjrEF1K+RyBkiFW4CHQa/jetpXgL+WQTTX1ikEeDUcITpytzw5u9inAPXSyaCCLBNtRItgaa8agVs5JQV/334/IQkTUtTu4VDhDzOdJpwWnT22vSY162aqKfsTO7MHA9AgMBAAECggEAcGuKyZY1ylVJ+/qHotAkKuyVgt7OpFIewL+cMk2op2hWjcOtEY0Cl+S8LjyQ2zj8YZwEmk5wtdrDzddzTrBw5IwUSATUO6ExTXsPn2XrNXC8KkxtQHQnv/sAsrKB8iUJia2BEBT/jBBxDUJY/rduZjwQJyPIsGBds5We+3xe0CF0EYDCjAg5ma0Bq4H5t6x98bfIx6h1IFk4YA8mp3ExA7+a9tS0n7KuL9NI4nNCoTB3yoEf5YpO4XIkEQGWUMXIyl9cRGzDPrE7/AII+fpbxu6qG5Z/auPUUdvSQh4OtCChtqf+giUj9HwSRaT12RkbqNRYLMKeoH4oKrEJbP2nAQKBgQD2KpSdr4axY8nlcoYGviuLheO5Aw1xL08FoKdoUvIc0GMffowzRk7/LX6sq3uVyrDgziOpDgEYxuV5WX/rB4qhaMZtdF+8eb/RpAZ3tt6edOA8Zhx6oqbjqlRAaIzwb3iep75qXGac+kfS5yBFyz40EUHl3ILZgW/d0dMBVPztjQKBgQCYX9fDMPNIed4Sn1nmr7Eq1A1BDdyAImJ34Bn4/5Kj54Kfv+TfDd/oLp6pnEK3ZSjnDsnTMaSySDn23TDTUVaLrmZw4QWL1b19le47iUcECX12qNK26URbRRD6Tv98oSpQQbHgp/TkKuHnSVbZOCV4GOdZw6T1MeaLKzZAa4ApcQKBgGDcEkwVc786z4dLz7a5fzLQBPGYZOKjRcmmFBj1gjSaPlZ3Gb1XLeA0S4KvmtouvfhGxDtRulbAdCySbcXR2td1/ZW107G6iiJ4Et9qAiCBRnYdi5kphNdR/wK04Lf+dIyg3kjFgM7FoBs5PDaaKSidnbtPT+E7kAPM+uSsRzVFAoGAJBrpvEWYD/9YgJ8jpUbSOyy960FGk1ISdQc0AE1GyPGtgP7uU3AtMw4A6H2vTVd6Bq35YsKrnNcCbR1iWWA3mqd7fJnFP6oo2V4ycgcIPcul3/0G2PKTEPFfoYAgh76EkTnP1UTXAU2r86rsGlJ0hm2YPCvgpXzqfOWDWGZgmvECgYEAg883OmkPuA7+DCk7d3K/a7fI+/PzJ8/7r8Qkin3L0YjZPoSzjxTe5GMCXXzreh0jEOScbvQGr1lMl+hqXiy3yyT300Dd6MfhGfD3TBLuYM+KY9omzD0sdodLhwIXonzjDNMhOwWYbRgVwmuNWR/gAj1PVeI1hqO5bfSVhv8Y6fk=",
        "environment": "PROD",
    },
    # "merchant-2": {
    #     "name": "leo-test2(PROD)",
    #     "appId": "ab124e76c8164233a89160c45a89653c",
    #     "merchantKey": "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCcpeFqLTpfiYRKfCBdTjMSfPxYrHoDr4cNdiUhHPwIv/TmfavO9v13Wy3bV/adQms2esiJlDl+fbN5/GWKEO4OHia3Y2tB/QsdHQqf7mz9lQjhXbqfOKGBY9X+2kApictcYvmr3xfXEkUM8nNH04JKxeVnwvvUm/BJlEo1OFoSkGRXkFo1T1n8/klxUdafP72M9gaY0yuVBRdCjnN5RVNZj1R1+fTCkip7PxQMp8ctl2ndhUicqXpSthweidR7ZSU2RimOvt3tdI3Fob1cA+9K5emQ4pXbhCuT3sR2wi0IC4D+G0PsROMD63WukLnB1X2UqKpDeVUnipRKVGBiXGszAgMBAAECggEBAI3NY7a35oWheM3se2e7aGQuHEkxKOq5NGotLwNAt648Bje4P5UE5QHs2iAbCrXk8CTLFUnlkf49UAD3R/upw7Wn+ag9KVT8+diK95k7PhJ3nShVrqB/pUP52jfv3fE8OYkSV60MMQqSEUvdFhpJD0MczcQWL92Qo/4XbO2sa20tNkAPm5LiJRGzs7mVRzCwFr9tNOgPai5D4A+HlqQyHRyO4yrtRVWMQnoS/FeUILBy/YotLOkBnaTaEhkn3zR8m+Iqz8iQcSIuKJGL5fvWCn5Vwi5qngzLNgHNzWZhA9zpCNnI1JMSkWaKHZthKiFsC860K2z10P70IYnalgZSrbECgYEA5xZjvQBTGdi7lkAf/GTkrLh9gVaPF+Wpct/7IANrhwwG/SUVKwbKfcIdZre0EdRyRjkGU476mV0yzc7U0IEWFjHOReL50MDxlsybNI1vVmEqGBGXcySCiUjZ1e0njx/oOTS+ea9p5fK3V1GDCL6I+5oBy2OWJmyaMLF+gP28o98CgYEArYkXTIMBGdmJR+dS5zDW8nzs6DVLEP5k0sZ/lnvqI17wmswFH+LVcJygyDQ/9Ky7EINIlO/uqY8q60p1wz2QvfwB9O8poUrtgJesh/8x2SWF7bwZWHMUpJw2uSrFzTxOGKT6g/QAlrCmbRCwfsPOHKo+XbEQE9OKAYOR5Ha4Ay0CgYA/RYoZfbVDJmx2PyiC2r0h7YGvoBud12wF3/3KTiVq3IgtV7HsDffzZurV7QaIuzpur75jsoo646G9aBws2qtJeGmaCQONfMapG2yDfxY0+HWmEWr+Q8jZ/fBm+oASWBIlV6Ovfa/pHgPFDLRr+H9ZJFnJboL2ElZFbtPMTa0Q0QKBgByFQnoFseGgugpCP4LVqQ4TcBA96gdx9/oYO5Hs7a9AhES8sT7rVe77HwWoaLZ6yQfOu9gWkt/1MrWW+EHNVYOT7nJl+C6VFPGke+uiCnxIyXkoB/Zce5EOR4QpPncbqS4ttyqGqK4bfE7Chm9fGPnnFPbrCdxoUO8sw4aL6HRFAoGBAMnNEORMsNx9GhOyKVpt+POsCV8Kz9x4c6I67wbzXO1nq8pW/TdTrJELwbLlF1Ysnv2dfqNFmuetUHz1vOpQ4klTxQQCstzK6mkEJMTjDMi86PN3vkpNR32ZO+WAVPbKdCEW7LmHTYmKvwmbZFi1dDVHfBnHLfLjvwkbOeDdOsZ5",
    #     "environment": "PROD",
    # },
    "merchant-3":{
        "name": "HK21数娱(PROD)",
        "appId": "e3c8ad5ebe51464b99bee3a4bf54bf32",
        "merchantKey": "MIIEvwIBADANBgkqhkiG9w0BAQEFAASCBKkwggSlAgEAAoIBAQCdpXzn88k39bN1ltEJdPhalw7NzhrEZMv+yy8mUEbyTRi8snw1pyBUibS6vFaROQ7AHokNPDYBIIi4Z6VefZW2BvQKyaT6Tqu2DI52ONhy78ajBRdwahtnFIUKMoG851HO/QU+OENZAgNMXYUnXk3PUMfdgtWopNQoXkbpegWCzEnXjEncNejs27igbQbBb72cuqpfDwamxjzFpiVHYLpiCW8+rxhQJiMFA5zuvdRdm3k0giukOwD6GDbGHrni1IIap9RHCQAmiC/APEElDS7K7t10tPhmkaCj/yufk9aAO6VOrLDAw+bJ37X6UezksOYW4uI8WN/HMK+jCefZ2pRJAgMBAAECggEABRvz7GCOSO4BnvIAXFoaInV62ViwrWTG578WDBvV8Mxm3Na8B9Eezx6XaOXpuFMtEzTqJC+rYGX5iGBzj5hqXbfj+OWIH0SldAT8KQC2oyL6QRZNKCuIL9MObMIuSj0E/bxdiyKvrBbQnIz7X8dCplFr6NXwrsKIzbYgfjiiLRb8tDyIh8MSHvEE2Pow+1WvQDxxYj1mAAFCs6CuaRW86o5i7WDGA+3keX5V6kojc/JZCbPSfCqGLbrDIkKpcDGezC0FIT/8X40PdmjvMK4aUV49lCyd9qapvWBfogsov6fFNiMGA7UA8ttKRfMPXj8laRVwHkYcmGfRf079VTmIwQKBgQDonHnqI6DIu+QIJSX1Oo/ydXnl2HbPYXb7qar2LwFMugx4/6p8KE3H75tjDJdkNT+0sdYaw3nRytBcEsxbj5/Gj2unzltogUfePcHWwmEDXCDqS6tv0jCteng5EDyENlPn4YM/Zcagrg60ubRlaFN/7W8+Cx8OBzFfSonaSx8l/QKBgQCtf2HUWxn2AVenkB/ID/Q2bqReejTfW5NjO2SFLgy/GOK/y9R44IELnA8bb2bUqssEJI6iefGYQQFcvyh2FhdyC/rufOHyVn6hHx2oYgja+/7FEaGfU7NX6xSQ4e1nKYqWoLgg/wZa2y9ctCkunsYO31h/ljM0wtcRxtgznkvTPQKBgQDAyqBJLUpf1UrEbXWucOFJxZBIrkaaz188an2mGYNsQm+AAfcdfJIq+i7Bw3feuDua2iJogEeBWCWlincSFFIK0mgZ5vDgBva3/lugUe7yR/OH/TuULJPn1K+8K/bcZeLZN5H+g65DEsBhjeE0g2lhiDtBIxqUF+YV4sOqx8SDSQKBgQCmSqSa5GLCrtC0E2jS2a/KCExVHa7VsrFW+FNFbzjaZODY0mYpIY2ucfrs4d7e0YDazKtFwbm1pADJQ5Nlc5EvR5pQwbPTEeI3TlqfzK8OLWAoxNhznMcV6oUAxPtF2MQz0YIKZkVSCimgIjIitB3DnYD2cSFNXb7EFCGfgAbPRQKBgQCrP28mXXCKR9th2517O/+QxV/91pm87k3djDkTfzjjEVTcczmNH0GRAGFyMTKE86VXbK3LI2ujqbWm1gsjPMa4KNvhIiiMeP7peEcGKMAcJTgkVbbIpDRkFH3SwaF3qnrVG1aZgnHVcgJXR63N0wPatg9SZT8v3pcEHTIXrQE4bA==",
        "environment": "PROD",
    },
    "merchant-4":{
        "name": "emma@checus.com(UAT)",
        "appId": "321811a8542a432b87a9b0526c125778",
        "merchantKey": "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQDJcir5bZrpzFZYv1MdXbr+LIWDxe+WHtjzdqfbD9H+kegrNCyfrmsTr78xa+KElac3xNxWcyLk7WwkT++1hkgNR8kSaxy0/CSzkFxi9cjldIpOO4hPJdYdrrkuPgkmkjIzc//zgYgx4ECKzX0k2r/bG9WH9Vel1xeXIXeocot0zU0iV8UntH8skLHGiYD82UbacnCKQABor83PFt1Yf+msOSnK4uzBYQRZ8Cks3EbV1C5g2SaiIbjfsMXAXez8Qh5JPdUNJU3j/V5E8pRFopNmmKlPI1YwJWyaPekWbZxSpYaum7sZzbrGyZhrdNB31PqFF6dEZik6cmmcWibiNv8XAgMBAAECggEAZyP4UttGjNxdfXUARjHecxMyjSSEJhXHOOiQyv2PpErqV2yQSHXSRzMdrl0xjnbdNhWqRu0Oea4CR5lR/1wwefQ+RBrpiNTsqa+JTfXQFYOU6LdcdEHIHkx+bem/X6tM3sFO1EuHAxpxkV/i6kLCJppauxDn/nZhkrTFAk8bjgJB2eUEfJwS5dyLXIE6Wc4Xn7IbFusbfQbdjXOp6ashGoSc0AyZyaFuUyBsmCvTzXoO/g+kXiYlvrI7fKQ0yRa/IzgLb06BETuAv83vGIU9kOF1q3Yy+O42XN9GaElyqPszhgy9aEOiQAZvsEqf7RBkWNyp4Q7AABk7daQvtSt4iQKBgQD8cP1kDeAjJPc5g/vWeRVlEzJFIhCO1rkITHwfOIZF0zBlBleQlPUfwCxWkuVBIO0L9XWfxZxXl/VxR+89lJCQBLMKvz55ODHtpoxz4CaUwhW7aqokFae3ERuJigMVLHrgSd6X/mxVDN3QvxIHGhVpUycm5j1vCx3yhNZDfpghDQKBgQDMSSVaXfo8I80v1cFskowb1rHBdYzgSuzXZ/BDks9/acGGJjnxGFMFm7Rl/onPPyN6ddYGBxDEeiNz6V7nk7u3WA5xiP2lo39QtAPa0GX35b3Qu+jcqY+ucov5s36MKnaC9CLwRevB/0fziT47rYhhrZY9173svNAZz06QjECvswKBgQD3n2YPZUT9dF9F/d9k7HU+JmxjQBz54Eq0h0Ih5fJgP97y2hu+6T7hnEJh0cor7r5XwrlUtiS8D4VlT2iwATEk9FckLaB8i9D+Cycu6ystNIzYwLKQnuVbP97BNa38cRs/M3azpZBihTJ4d1SZvs5N+JEpKSQN7tu7bu42WtGjaQKBgEK1jB4TXDixVDrPqacjv98DX+6VzVgc/3Rj+6CFW3728Pw2lWs2jz3gl6tK0IO90X8W5bn4KrCOVe9vAM/MfVskxSqsGnAxkMywzCVzMikee7qi8irEsCe+PhlfVO6+mw6uXI5rts4V59AOPCVOyJ9lCQ/O2LVq/uW+vaAUPLdjAoGBAJF608N9k9shTFiTlqoVYtNI64x8xT5N5QaKenvSfQ2XrTIcBKwWDH7M1CxH55l219TyybW2ATNf11XaTSAdYoZa+RCOoEyCoFOhdlCOquISZ8rlI7gII67xFk10rB+2Bg47hStJm9mabtE0y6DzYMQO6SIiQ/WiDs7E8UskOMjx",
        "environment": "UAT"
    },
    "merchant-5":{
        "name": "P07全支付方式(SIM)",
        "appId": "e4b7934f99da465ba1d7b449206cba77",
        "environment": "SIM"
    },
    "merchant-6":{
        "name": "P09全支付方式(SIM)",
        "appId": "89a51739b4a740b1a2098b89db4aebbe",
        "environment": "SIM"
    },
    "merchant-7":{
        "name": "收GST税费(SIM)",
        "appId": "5992228a1c7c40729e5000250cf8e3c4",
        # "merchantKey": "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCT9Ip57u/Xo6UosVdB0qCn3czvrAoGWDWm9bSo2eOtqrS+0Dh88VBxLS1qsk75mFB8gR88uxsGJNz4MpC3UdFzAZhiXCFUGPJeh2gdPiR++44l1tmrrD4JYUnBxOgb2AbnydtP1qytCg1EecGHcsvl6fItBkS51pMHJEKlqefQpbLVRudeTKZKHvSejUOqADWsTQOCtHs0lXBEP/Ss9rIvIhd69BKLDGVity41OV79gHpcuXlFKlujVJWG5XdwVbDmH0hdF4AA+viNlDoDWM4ik1UJk156IdQa+aC1KXC8+DFw6ZO4LHGzvboFFrHraJ1dpwA4KXVRj7Ob4TAEHKrvAgMBAAECggEAPM0dqwYZ4hAJ6zMVnKMmClYHxeZ5KCpPwhDu8QS5n8CrDk8bJ50zZY8fPt2PvtptGP0nDRoG/PthI04EUpF49T4OlT0vJRQrZdVXX80NynEt9TbZtMbPp6MnYE2+5NJd5Br72U9rHqEm2qD+et8eE5mUQBR3YbdgLGsmSFYOQZt2bHKoe2Fy/OfeoDYj950xIRHkq+cCb7bXmwFuzc7vnk6AatP4xSIypwwtqAMc2Iv2hGfqBSV6ruZCWu1IvnFGlQZi0YT3KDr2NO6ZOAh3NO0vMRl4TkQroKOgyCxtI3QWxTUd4DUvQSC45qy9ViapFQB7V6z2raV1xuW9bCMjYQKBgQDFotaOzfUC1b14Ys87Z3V8R8dMIZmn7DhY7lLByl0kUeSVSf25VOf22ahO0P7OeXw6CDPhjDbY/c5nlWs3zLEbeDIFusolk3oXZRv0HzOwidcwJhYLdk+HXxSnQz6a/siThGyP+wUSrgdaGpKT5mx4NIBExJZt5I1yrp98LhQv7QKBgQC/pdzGY5xIe/75vf9QVRXgYaRYYlMTP01lCM8HxpltMRiQSN/OMZbqx0XOqQCv9n4BcFSivRmvi+000F00AddosawXtVpjY7YzZmZEsABRXnGokvQNecxZsRC5TeY4ymEZmJNXkGlEk0RxQnuP8WdfpCyyx/EIxRDSR8C62iwSywKBgHSHA3yloM2wGovNrqQ25wWFCNQxh3iEBeEhe7f5ShutEVqYirnofvCD+wGlpmc1J/LLfVOCKaCdXUKjzdjTnqU0pEHOlXu8TaNXoTi54O85BqDEBAF0G4YUoIfSVSpsCPU5gg0OkzolU/5jZoM/vDrPscVaJ9vZgzDYFv7P6GUtAoGBAI2SnDXdzcxp9OBOr7WLNT7tQnecItx8DdNOH4oR9rMH6qpjexkZ3u+Ox42zoPNb9pdfgNY7NSdOCavTJJbPqW4ImiVlbeEv/p+XzIJ/NazmRLYP4MO3rvKu77jDyAc50WMUJ/wujOUAmTXFs/uQjBnF8NMdCny8/wEnykL9+kLjAoGBAJKfe3icUp5VHoKC6YSh1hfcl3MEhv5oKZqXZqh3kMC2hjbXJqqFpAnd8QWszNMHfGxneN8kxB5SbW7LMe5kcIt+U3+cifJEAwkf17bPJwj0vlPQ3YyHi9jyj6ezFi4a5xzv3RWE7F1RfXbpm3dEhgSQFNoSqWtX2fFcxCZwiL9i",
        "environment": "SIM"
    },
    "merchant-8":{
        "name": "收GST税费+代缴税(SIM)",
        "appId": "6b9c45fde9c74e009de154942f1a8b66",
        # "merchantKey": "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCT9Ip57u/Xo6UosVdB0qCn3czvrAoGWDWm9bSo2eOtqrS+0Dh88VBxLS1qsk75mFB8gR88uxsGJNz4MpC3UdFzAZhiXCFUGPJeh2gdPiR++44l1tmrrD4JYUnBxOgb2AbnydtP1qytCg1EecGHcsvl6fItBkS51pMHJEKlqefQpbLVRudeTKZKHvSejUOqADWsTQOCtHs0lXBEP/Ss9rIvIhd69BKLDGVity41OV79gHpcuXlFKlujVJWG5XdwVbDmH0hdF4AA+viNlDoDWM4ik1UJk156IdQa+aC1KXC8+DFw6ZO4LHGzvboFFrHraJ1dpwA4KXVRj7Ob4TAEHKrvAgMBAAECggEAPM0dqwYZ4hAJ6zMVnKMmClYHxeZ5KCpPwhDu8QS5n8CrDk8bJ50zZY8fPt2PvtptGP0nDRoG/PthI04EUpF49T4OlT0vJRQrZdVXX80NynEt9TbZtMbPp6MnYE2+5NJd5Br72U9rHqEm2qD+et8eE5mUQBR3YbdgLGsmSFYOQZt2bHKoe2Fy/OfeoDYj950xIRHkq+cCb7bXmwFuzc7vnk6AatP4xSIypwwtqAMc2Iv2hGfqBSV6ruZCWu1IvnFGlQZi0YT3KDr2NO6ZOAh3NO0vMRl4TkQroKOgyCxtI3QWxTUd4DUvQSC45qy9ViapFQB7V6z2raV1xuW9bCMjYQKBgQDFotaOzfUC1b14Ys87Z3V8R8dMIZmn7DhY7lLByl0kUeSVSf25VOf22ahO0P7OeXw6CDPhjDbY/c5nlWs3zLEbeDIFusolk3oXZRv0HzOwidcwJhYLdk+HXxSnQz6a/siThGyP+wUSrgdaGpKT5mx4NIBExJZt5I1yrp98LhQv7QKBgQC/pdzGY5xIe/75vf9QVRXgYaRYYlMTP01lCM8HxpltMRiQSN/OMZbqx0XOqQCv9n4BcFSivRmvi+000F00AddosawXtVpjY7YzZmZEsABRXnGokvQNecxZsRC5TeY4ymEZmJNXkGlEk0RxQnuP8WdfpCyyx/EIxRDSR8C62iwSywKBgHSHA3yloM2wGovNrqQ25wWFCNQxh3iEBeEhe7f5ShutEVqYirnofvCD+wGlpmc1J/LLfVOCKaCdXUKjzdjTnqU0pEHOlXu8TaNXoTi54O85BqDEBAF0G4YUoIfSVSpsCPU5gg0OkzolU/5jZoM/vDrPscVaJ9vZgzDYFv7P6GUtAoGBAI2SnDXdzcxp9OBOr7WLNT7tQnecItx8DdNOH4oR9rMH6qpjexkZ3u+Ox42zoPNb9pdfgNY7NSdOCavTJJbPqW4ImiVlbeEv/p+XzIJ/NazmRLYP4MO3rvKu77jDyAc50WMUJ/wujOUAmTXFs/uQjBnF8NMdCny8/wEnykL9+kLjAoGBAJKfe3icUp5VHoKC6YSh1hfcl3MEhv5oKZqXZqh3kMC2hjbXJqqFpAnd8QWszNMHfGxneN8kxB5SbW7LMe5kcIt+U3+cifJEAwkf17bPJwj0vlPQ3YyHi9jyj6ezFi4a5xzv3RWE7F1RfXbpm3dEhgSQFNoSqWtX2fFcxCZwiL9i",
        "environment": "SIM"
    }
}



"""出款商户配置列表"""
PAYOUT_CONFIGURATIONS = [
    {
        "id": "config-1",
        "name": "俄罗斯-银行转账配置 (个人)",
        "merchant_id": "merchant-1",
        "payout": {
            "country": "RU",
            "countryName": "俄罗斯",
            "paymentMethod": "BankTransfer",
            "paymentMethodName": "银行转账",
            "paymentType": "BANK_TRANSFER",
            "tradeCurrency": "RUB",
            "fields": {
                "payeeAccountNo": "12345678901234567890",
                "payeeName": "Ivanov, Ivan",
                "firstName": "Ivan",
                "middleName": "Ivanovich",
                "lastName": "Ivanov",
                "payeePhone": "79123456789",
                "payeeDocumentId": "123456789012",
                "bankCode": "044525225",
                "remark": "Payment for services according to contract 123 from 01.02.2024 to Ivanov Ivan",
                "purpose": "GAME",
            },
        },
    },
    {
        "id": "config-2",
        "name": "俄罗斯 - 企业银行转账配置",
        "merchant_id": "merchant-2",
        "payout": {
            "country": "RU",
            "countryName": "俄罗斯",
            "paymentMethod": "BankTransfer_2B",
            "paymentMethodName": "企业银行转账",
            "paymentType": "BANK_TRANSFER_2B",
            "tradeCurrency": "RUB",
            "fields": {
                "payeeAccountNo": "12345678901234567890",
                "payeeName": "OOO TechCompany",
                "payeeDocumentType": "123456789",
                "payeeDocumentId": "1234567890",
                "bankCode": "044525225",
                "remark": "Payment for IT services contract 456",
                "payeeType": "CORPORATION",
                "purpose": "SERVICE",
            },
        },
    },
    {
        "id": "config-3",
        "name": "俄罗斯 - SBP快速支付配置",
        "merchant_id": "merchant-1",
        "payout": {
            "country": "RU",
            "countryName": "俄罗斯",
            "paymentMethod": "SBP",
            "paymentMethodName": "快速支付系统",
            "paymentType": "REALTIME_PAYMENT",
            "tradeCurrency": "RUB",
            "fields": {
                "payeePhone": "71234567890",
                "targetOrg": "SBERBANK",
                "remark": "Payment for goods contract 789",
                "purpose": "GOODS",
            },
        },
    },
    {
        "id": "config-4",
        "name": "哈萨克斯坦 - 银行卡配置",
        "merchant_id": "merchant-3",
        "payout": {
            "country": "KZ",
            "countryName": "哈萨克斯坦",
            "paymentMethod": "CARD",
            "paymentMethodName": "银行卡",
            "paymentType": "CARD",
            "tradeCurrency": "KZT",
            "fields": {
                "payeeAccountNo": "1234567890123456",
                "payeeName": "Nurlan Kazakov",
                "firstName": "Nurlan",
                "lastName": "Kazakov",
                "payeePhone": "77012345678",
                "targetOrg": "KASPI",
                "remark": "Gaming rewards payment",
                "purpose": "GAME",
            },
        },
    },
    {
        "id": "config-5",
        "name": "印尼 - DANA钱包配置",
        "merchant_id": "merchant-2",
        "payout": {
            "country": "ID",
            "countryName": "印度尼西亚",
            "paymentMethod": "DANA",
            "paymentMethodName": "DANA钱包",
            "paymentType": "WALLET",
            "tradeCurrency": "IDR",
            "fields": {
                "payeeAccountNo": "081234567890",
                "payeeName": "Ahmad Suryadi",
                "firstName": "Ahmad",
                "lastName": "Suryadi",
                "targetOrg": "DANA",
                "remark": "Gaming payout",
                "purpose": "GAME",
            },
        },
    },
    {
        "id": "config-6",
        "name": "印尼 - 银行转账配置",
        "merchant_id": "merchant-2",
        "payout": {
            "country": "ID",
            "countryName": "印度尼西亚",
            "paymentMethod": "BankTransfer",
            "paymentMethodName": "银行转账",
            "paymentType": "BANK_TRANSFER",
            "tradeCurrency": "IDR",
            "fields": {
                "payeeAccountNo": "1234567890",
                "payeeName": "Budi Santoso",
                "firstName": "Budi",
                "lastName": "Santoso",
                "payeePhone": "081234567890",
                "targetOrg": "BCA",
                "remark": "Service payment",
                "purpose": "SERVICE",
            },
        },
    },
]