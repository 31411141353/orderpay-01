// 页面功能

let selectedMerchantData = null

function hideElement(elementId) {
  document.getElementById(elementId).style.display = "none"
}

function showElement(elementId) {
  document.getElementById(elementId).style.display = "block"
}

function setElementValue(elementId, value) {
  const element = document.getElementById(elementId);
  if (element.tagName.toLowerCase() === 'input' || element.tagName.toLowerCase() === 'select' || element.tagName.toLowerCase() === 'textarea') {
    element.value = value;
  } else {
    element.textContent = value;
  }
}


function getElementValue(elementId) {
  return document.getElementById(elementId).value
}

document.addEventListener("DOMContentLoaded", () => {
  const merchantSelect = document.getElementById("merchant")
  const environmentSelect = document.getElementById("environment")
  const orderForm = document.getElementById("orderForm")

  // 商户选择处理
  merchantSelect.addEventListener("change", function () {
    const selectedValue = this.value
    const selectedOption = this.options[this.selectedIndex]

    if (selectedValue === "custom") {
      hideElement("merchantDisplay")
      showElement("customMerchantForm")
      selectedMerchantData = null
    } else if (selectedValue) {
      showElement("merchantDisplay")
      hideElement("customMerchantForm")

      selectedMerchantData = {
        environment: selectedOption.dataset.environment,
        appId: selectedOption.dataset.appid,
        merchantKey: selectedOption.dataset.key,
      }

      setElementValue("displayEnvironment", selectedMerchantData.environment)
      setElementValue("displayAppId", selectedMerchantData.appId)
    } else {
      hideElement("merchantDisplay")
      hideElement("customMerchantForm")
      selectedMerchantData = null
    }
  })

  // 环境选择处理
  environmentSelect.addEventListener("change", function () {
    const isTestEnv = this.value === "SIM"
    const merchantKeyGroup = document.getElementById("merchantKeyGroup")
    const testEnvNote = document.getElementById("testEnvNote")

    if (isTestEnv) {
      merchantKeyGroup.style.display = "none"
      testEnvNote.style.display = "block"
    } else {
      merchantKeyGroup.style.display = "block"
      testEnvNote.style.display = "none"
    }
  })

  // 订单提交处理
  orderForm.addEventListener("submit", (e) => {
    e.preventDefault()

    const formData = {
      merchant: document.getElementById("merchant").value,
      environment: selectedMerchantData?.environment || getElementValue("environment"),
      appId: selectedMerchantData?.appId || getElementValue("appId"),
      merchantKey: selectedMerchantData?.merchantKey || getElementValue("merchantKey"),
      orderNumber: getElementValue("orderNumber"),
      expireTime: getElementValue("expireTime"),
      subject: getElementValue("subject"),
      totalAmount: getElementValue("totalAmount"),
      country: getElementValue("country"),
      currency: getElementValue("currency"),
      paymentMethodType: getElementValue("paymentMethodType"),
      targetOrg: getElementValue("targetOrg"),
    }

    // 发送到后端
    fetch("/api/orderpay", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(formData),
    })
      .then((response) => response.json())
      .then((data) => {
        // 显示完整的后端响应
        document.getElementById("responseData").value = JSON.stringify(data, null, 2)

        // 如果响应中包含paymentLink字段，显示支付链接卡片
        if (data.code === "APPLY_SUCCESS" && data.data && data.data.redirectUrl) {
          const paymentLink = document.getElementById("paymentLink");
          paymentLink.href = data.data.redirectUrl;
          paymentLink.textContent = data.data.redirectUrl;
          showElement("paymentLinkCard");
        }
        else {
        hideElement("paymentLinkCard");
      }

        // 响应卡片
        showElement("responseCard")
      })
      .catch((error) => {
        console.error("Error:", error)
        alert("订单提交失败，请重试")
        hideElement("paymentLinkCard");
      })
  })
})

function copyPaymentLink() {
  const paymentLink = document.getElementById("paymentLink");
  const url = paymentLink.href;

  navigator.clipboard.writeText(url)
    .then(() => {
      alert("链接已复制到剪贴板");
    });
}