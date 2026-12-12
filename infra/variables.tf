# Only this IP range can reach the app. Use your public IP followed by /32.
variable "allowed_cidr" {
  type = string
}