from model.mongo.log_document import LogSistema


class LogSistemaRepository:

    def get_all(self):

        return LogSistema.objects()

    def get_by_id(self, log_id):

        return LogSistema.objects(
            id=log_id
        ).first()

    def create(
        self,
        accion,
        usuario,
        fecha
    ):

        log = LogSistema(
            accion=accion,
            usuario=usuario,
            fecha=fecha
        )

        log.save()

        return log

    def delete(
        self,
        log_id
    ):

        log = self.get_by_id(
            log_id
        )

        if log:

            log.delete()

            return True

        return False

    def count(self):

        return LogSistema.objects.count()