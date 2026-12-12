# Infraestructura con Terraform

## 1. Preparar AWS Academy

Inicia el laboratorio de AWS Academy y copia sus credenciales en:

```powershell
notepad "$HOME\.aws\credentials"
```

Guarda el archivo y no lo copies dentro del proyecto.

## 2. Revisar los cambios

Abre PowerShell en la raíz del proyecto y ejecuta:

```powershell
Set-Location .\infraestructura
terraform init
terraform validate
terraform plan
```

Cuando Terraform pida `var.ip_publica_ssh`, escribe tu IP pública sin `/32`.

## 3. Crear o actualizar

Si el plan es correcto:

```powershell
terraform apply
```

Escribe `yes` para confirmar. Al terminar, Terraform mostrará la IP pública de la EC2.

## 4. Conectarse por SSH

Descarga `labsuser.pem` desde AWS Academy y ejecuta, sustituyendo la ruta y la IP:

```powershell
ssh -i "C:\ruta\labsuser.pem" ubuntu@IP_PUBLICA
```

## 5. Apagar y eliminar los recursos

Para evitar consumir el presupuesto del laboratorio:

```powershell
terraform destroy
```

Escribe `yes` para confirmar.

> Al reiniciar AWS Academy, actualiza primero las credenciales. Si cambia tu IP pública, introduce la nueva cuando Terraform la solicite.
