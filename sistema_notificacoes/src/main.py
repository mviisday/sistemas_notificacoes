"""
Sistema de Gerenciamento de Notificações
Demonstração acadêmica dos padrões Factory Method (criacional) e Adapter (estrutural).

Execução:
    python src/main.py
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class Notification:
    recipient: str
    subject: str
    message: str


class NotificationChannel(ABC):
    """Target: interface comum esperada pelo serviço de notificações."""

    @abstractmethod
    def send(self, notification: Notification) -> bool:
        pass


# Serviços externos simulados. Cada um possui uma interface própria.
class LegacyEmailProvider:
    def dispatch_email(self, address: str, title: str, body: str) -> bool:
        print(f"[PROVEDOR E-MAIL] Para: {address} | Assunto: {title} | {body}")
        return True


class SmsGateway:
    def transmit(self, phone_number: str, text: str) -> bool:
        print(f"[GATEWAY SMS] Para: {phone_number} | Mensagem: {text}")
        return True


class PushPlatform:
    def publish(self, device_token: str, heading: str, content: str) -> bool:
        print(f"[PLATAFORMA PUSH] Token: {device_token} | {heading}: {content}")
        return True


# Adapters: convertem a interface comum nas chamadas específicas dos provedores.
class EmailAdapter(NotificationChannel):
    def __init__(self, provider: LegacyEmailProvider):
        self._provider = provider

    def send(self, notification: Notification) -> bool:
        return self._provider.dispatch_email(
            notification.recipient, notification.subject, notification.message
        )


class SmsAdapter(NotificationChannel):
    def __init__(self, gateway: SmsGateway):
        self._gateway = gateway

    def send(self, notification: Notification) -> bool:
        text = f"{notification.subject}: {notification.message}"
        return self._gateway.transmit(notification.recipient, text)


class PushAdapter(NotificationChannel):
    def __init__(self, platform: PushPlatform):
        self._platform = platform

    def send(self, notification: Notification) -> bool:
        return self._platform.publish(
            notification.recipient, notification.subject, notification.message
        )


# Factory Method: criadores definem qual canal concreto será construído.
class NotificationCreator(ABC):
    @abstractmethod
    def create_channel(self) -> NotificationChannel:
        pass

    def notify(self, notification: Notification) -> bool:
        channel = self.create_channel()
        return channel.send(notification)


class EmailCreator(NotificationCreator):
    def create_channel(self) -> NotificationChannel:
        return EmailAdapter(LegacyEmailProvider())


class SmsCreator(NotificationCreator):
    def create_channel(self) -> NotificationChannel:
        return SmsAdapter(SmsGateway())


class PushCreator(NotificationCreator):
    def create_channel(self) -> NotificationChannel:
        return PushAdapter(PushPlatform())


class NotificationService:
    """Orquestra o envio sem conhecer as APIs específicas dos provedores."""

    def __init__(self):
        self._creators = {
            "email": EmailCreator(),
            "sms": SmsCreator(),
            "push": PushCreator(),
        }

    def send(self, channel_name: str, notification: Notification) -> bool:
        creator: Optional[NotificationCreator] = self._creators.get(
            channel_name.lower()
        )
        if creator is None:
            raise ValueError(f"Canal não suportado: {channel_name}")
        return creator.notify(notification)


def main() -> None:
    service = NotificationService()

    examples = [
        ("email", Notification(
            "aluno@exemplo.com", "Confirmação de cadastro",
            "Seu cadastro foi realizado com sucesso."
        )),
        ("sms", Notification(
            "+5521999999999", "Aviso",
            "Sua solicitação foi atualizada."
        )),
        ("push", Notification(
            "device-token-123", "Nova mensagem",
            "Você recebeu uma nova mensagem."
        )),
    ]

    for channel, notification in examples:
        result = service.send(channel, notification)
        print(f"Resultado do envio ({channel}): {'SUCESSO' if result else 'FALHA'}\n")


if __name__ == "__main__":
    main()
