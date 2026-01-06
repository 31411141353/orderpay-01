// Payout page functionality

let currentConfigData = null

// Field name translations
const fieldLabels = {
  payeeAccountNo: "收款方账号",
  payeeName: "收款方全名",
  firstName: "收款方名",
  middleName: "收款方中间名",
  lastName: "收款方姓",
  payeePhone: "收款方手机号",
  payeeDocumentType: "税务登记代码(KPP)",
  payeeDocumentId: "税号/证件号",
  bankCode: "银行代码(BIK)",
  targetOrg: "目标机构",
  payeeType: "收款方类型",
  remark: "备注/附言",
  purpose: "付款目的",
}

function getElementValue(id) {
  return document.getElementById(id).value
}

function setElementValue(id, value) {
  document.getElementById(id).textContent = value
}

function showElement(id) {
  document.getElementById(id).style.display = "block"
}

function hideElement(id) {
  document.getElementById(id).style.display = "none"
}

document.addEventListener("DOMContentLoaded", () => {
  const configSelect = document.getElementById("config")
  const payoutForm = document.getElementById("payoutForm")

  // Configuration selection handler
  configSelect.addEventListener("change", function () {
    const selectedOption = this.options[this.selectedIndex]

    if (this.value) {
      try {
        currentConfigData = JSON.parse(selectedOption.dataset.config)
        displayConfigDetails(currentConfigData)
      } catch (error) {
        console.error("Error parsing config:", error)
      }
    } else {
      hideConfigDetails()
      currentConfigData = null
    }
  })

  // Form submission handler
  payoutForm.addEventListener("submit", (e) => {
    e.preventDefault()

    if (!currentConfigData) {
      alert("请先选择出款配置")
      return
    }

    const formData = {
      configId: document.getElementById("config").value,
      orderId: getElementValue("orderId"),
      tradeAmount: getElementValue("tradeAmount"),
    }

    fetch("/api/create-payout", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(formData),
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.success) {
          document.getElementById("payoutResponseData").value = data.message
          showElement("payoutResponseCard")
        } else {
          alert(data.message || "出款请求失败")
        }
      })
      .catch((error) => {
        console.error("Error:", error)
        alert("出款请求失败，请重试")
      })
  })
})

function displayConfigDetails(config) {
  // Display merchant info
  setElementValue("merchantName", config.merchant.name)
  setElementValue("merchantEnv", config.merchant.environment)
  setElementValue("merchantAppId", config.merchant.appId)
  setElementValue("merchantKey", config.merchant.merchantKey ? "****************" : "无需密钥")

  // Display payment config
  setElementValue("paymentCountry", `${config.payout.countryName} (${config.payout.country})`)
  setElementValue("paymentMethodName", config.payout.paymentMethodName)
  setElementValue("paymentType", config.payout.paymentType)
  setElementValue("tradeCurrency", config.payout.tradeCurrency)

  // Display recipient fields
  const recipientFieldsContainer = document.getElementById("recipientFields")
  recipientFieldsContainer.innerHTML = ""

  for (const [key, value] of Object.entries(config.payout.fields)) {
    const fieldDiv = document.createElement("div")
    fieldDiv.className = "info-item"

    const labelP = document.createElement("p")
    labelP.className = "info-label"
    labelP.textContent = fieldLabels[key] || key

    const valueP = document.createElement("p")
    valueP.className = "info-value"
    valueP.textContent = value

    fieldDiv.appendChild(labelP)
    fieldDiv.appendChild(valueP)
    recipientFieldsContainer.appendChild(fieldDiv)
  }

  // Update currency label
  setElementValue("currencyLabel", config.payout.tradeCurrency)

  // Show all cards
  showElement("merchantInfoCard")
  showElement("paymentConfigCard")
  showElement("recipientInfoCard")
  showElement("orderInfoCard")
}

function hideConfigDetails() {
  hideElement("merchantInfoCard")
  hideElement("paymentConfigCard")
  hideElement("recipientInfoCard")
  hideElement("orderInfoCard")
  hideElement("payoutResponseCard")
}
