// Contact page functionality

let selectedMerchantData = null

function hideElement(elementId) {
  document.getElementById(elementId).style.display = "none"
}

function showElement(elementId) {
  document.getElementById(elementId).style.display = "block"
}

function setElementValue(elementId, value) {
  document.getElementById(elementId).value = value
}

function getElementValue(elementId) {
  return document.getElementById(elementId).value
}

document.addEventListener("DOMContentLoaded", () => {
  const merchantSelect = document.getElementById("merchant")
  const environmentSelect = document.getElementById("environment")
  const orderForm = document.getElementById("orderForm")

  // Merchant selection handler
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

  // Environment change handler for custom config
  environmentSelect.addEventListener("change", function () {
    const isTestEnv = this.value === "test"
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

  // Form submission handler
  orderForm.addEventListener("submit", (e) => {
    e.preventDefault()

    const formData = {
      merchant: document.getElementById("merchant").value,
      environment: selectedMerchantData?.environment || getElementValue("environment"),
      appId: selectedMerchantData?.appId || getElementValue("appId"),
      merchantKey: selectedMerchantData?.merchantKey || getElementValue("merchantKey"),
      orderNumber: getElementValue("orderNumber"),
      closeTime: getElementValue("closeTime"),
      productName: getElementValue("productName"),
      price: getElementValue("price"),
      country: getElementValue("country"),
      currency: getElementValue("currency"),
      paymentMethod: getElementValue("paymentMethod"),
      targetPrice: getElementValue("targetPrice"),
    }

    // Send to backend
    fetch("/api/create-order", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(formData),
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.success) {
          const responseText = `${data.message}\n订单ID: ${data.orderId}\n状态: ${data.status}`
          document.getElementById("responseData").value = responseText
          document.getElementById("paymentLink").value = data.paymentLink
          showElement("responseCard")
          showElement("paymentLinkCard")
        }
      })
      .catch((error) => {
        console.error("Error:", error)
        alert("订单提交失败，请重试")
      })
  })
})

function copyPaymentLink() {
  const paymentLink = document.getElementById("paymentLink")
  paymentLink.select()
  document.execCommand("copy")
  alert("链接已复制到剪贴板")
}
