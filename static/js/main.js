// Common utility functions

function showElement(id) {
  const element = document.getElementById(id)
  if (element) {
    element.style.display = "block"
  }
}

function hideElement(id) {
  const element = document.getElementById(id)
  if (element) {
    element.style.display = "none"
  }
}

function setElementValue(id, value) {
  const element = document.getElementById(id)
  if (element) {
    element.value = value
    element.textContent = value
  }
}

function getElementValue(id) {
  const element = document.getElementById(id)
  return element ? element.value : ""
}
