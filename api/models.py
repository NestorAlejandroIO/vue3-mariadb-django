# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class ManActividad(models.Model):
    act_id = models.AutoField(primary_key=True, db_comment='Id')
    act_nombre = models.CharField(max_length=255, db_comment='Nombre')
    act_fktipoactividad = models.ForeignKey('ManTipoActividad', models.DO_NOTHING, db_column='act_fktipoActividad', db_comment='TipoActividad')  # Field name made lowercase.
    act_fkestado = models.ForeignKey('ManEstado', models.DO_NOTHING, db_column='act_fkestado', db_comment='Estado')
    act_complejidad = models.IntegerField(db_comment='Complejidad')
    act_obligatorio = models.IntegerField(db_comment='Obligatorio')
    act_importancia = models.IntegerField(db_comment='Importancia')
    act_descripcion = models.CharField(max_length=255, db_comment='Descripcion')
    act_fechainicio = models.DateField(db_column='act_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    act_fechalimite = models.DateField(db_column='act_fechaLimite', db_comment='FechaLimite')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'man_actividad'


class ManArea(models.Model):
    are_id = models.AutoField(primary_key=True, db_comment='Id')
    are_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_area'


class ManAula(models.Model):
    aul_id = models.AutoField(primary_key=True, db_comment='Id')
    aul_nombre = models.CharField(max_length=255, db_comment='Nombre')
    aul_edificio = models.CharField(max_length=255, db_comment='Edificio')
    aul_numero = models.IntegerField(db_comment='Numero')

    class Meta:
        managed = False
        db_table = 'man_aula'


class ManCliente(models.Model):
    cli_id = models.AutoField(primary_key=True, db_comment='Id')
    cli_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cli_apellido = models.CharField(max_length=255, db_comment='Apellido')
    cli_fechanacimiento = models.DateField(db_column='cli_fechaNacimiento', db_comment='FechaNacimiento')  # Field name made lowercase.
    cli_fkgenero = models.ForeignKey('ManGenero', models.DO_NOTHING, db_column='cli_fkgenero', db_comment='G�nero')
    cli_correo = models.CharField(max_length=255, db_comment='Correo')
    cli_telefono = models.CharField(max_length=255, db_comment='Telefono')

    class Meta:
        managed = False
        db_table = 'man_cliente'


class ManDeber(models.Model):
    deb_id = models.AutoField(primary_key=True, db_comment='Id')
    deb_nombre = models.CharField(max_length=255, db_comment='Nombre')
    deb_fkdelegador = models.ForeignKey('ManDelegador', models.DO_NOTHING, db_column='deb_fkdelegador', db_comment='Delegador')
    deb_fklugar = models.ForeignKey('ManLugar', models.DO_NOTHING, db_column='deb_fklugar', db_comment='Lugar')
    deb_cooperativo = models.IntegerField(db_comment='Cooperativo')
    deb_horainicio = models.DateTimeField(db_column='deb_horaInicio', db_comment='HoraInicio')  # Field name made lowercase.
    deb_horafin = models.DateTimeField(db_column='deb_horaFin', db_comment='HoraFin')  # Field name made lowercase.
    deb_fkactividad = models.ForeignKey(ManActividad, models.DO_NOTHING, db_column='deb_fkactividad', db_comment='Actividad')

    class Meta:
        managed = False
        db_table = 'man_deber'


class ManDelegador(models.Model):
    del_id = models.AutoField(primary_key=True, db_comment='Id')
    del_nombre = models.CharField(max_length=255, db_comment='Nombre')
    del_fkgenero = models.ForeignKey('ManGenero', models.DO_NOTHING, db_column='del_fkgenero', db_comment='G�nero')
    del_fkparentesco = models.ForeignKey('ManParentesco', models.DO_NOTHING, db_column='del_fkparentesco', db_comment='Parentesco')
    del_fechanacimiento = models.DateField(db_column='del_fechaNacimiento', db_comment='FechaNacimiento')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'man_delegador'


class ManDomicilio(models.Model):
    dom_id = models.AutoField(primary_key=True, db_comment='Id')
    dom_nombre = models.CharField(max_length=255, db_comment='Nombre')
    dom_estado = models.CharField(max_length=255, db_comment='Estado')
    dom_municipio = models.CharField(max_length=255, db_comment='Municipio')
    dom_colonia = models.CharField(max_length=255, db_comment='Colonia')
    dom_calle = models.CharField(max_length=255, db_comment='Calle')
    dom_numerointerior = models.CharField(db_column='dom_numeroInterior', max_length=255, db_comment='NumeroInterior')  # Field name made lowercase.
    dom_numeroexterior = models.CharField(db_column='dom_numeroExterior', max_length=255, db_comment='NumeroExterior')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'man_domicilio'


class ManEstado(models.Model):
    est_id = models.AutoField(primary_key=True, db_comment='Id')
    est_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_estado'


class ManGenero(models.Model):
    gen_id = models.AutoField(primary_key=True, db_comment='Id')
    gen_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_genero'


class ManLugar(models.Model):
    lug_id = models.AutoField(primary_key=True, db_comment='Id')
    lug_nombre = models.CharField(max_length=255, db_comment='Nombre')
    lug_fkarea = models.ForeignKey(ManArea, models.DO_NOTHING, db_column='lug_fkarea', db_comment='Area')

    class Meta:
        managed = False
        db_table = 'man_lugar'


class ManMaestro(models.Model):
    mae_id = models.AutoField(primary_key=True, db_comment='Id')
    mae_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mae_apellido = models.CharField(max_length=255, db_comment='Apellido')

    class Meta:
        managed = False
        db_table = 'man_maestro'


class ManMateria(models.Model):
    mat_id = models.AutoField(primary_key=True, db_comment='Id')
    mat_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mat_fktipomateria = models.ForeignKey('ManTipoMateria', models.DO_NOTHING, db_column='mat_fktipoMateria', db_comment='TipoMateria')  # Field name made lowercase.
    mat_fkaula = models.ForeignKey(ManAula, models.DO_NOTHING, db_column='mat_fkaula', db_comment='Aula')
    mat_fkmaestro = models.ForeignKey(ManMaestro, models.DO_NOTHING, db_column='mat_fkmaestro', db_comment='Maestro')

    class Meta:
        managed = False
        db_table = 'man_materia'


class ManParentesco(models.Model):
    par_id = models.AutoField(primary_key=True, db_comment='Id')
    par_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_parentesco'


class ManProyecto(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pro_fktipoproyecto = models.ForeignKey('ManTipoProyecto', models.DO_NOTHING, db_column='pro_fktipoProyecto', db_comment='TipoProyecto')  # Field name made lowercase.
    pro_escolar = models.IntegerField(db_comment='Escolar')
    pro_fechainicio = models.DateField(db_column='pro_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    pro_fecharecomendada = models.DateField(db_column='pro_fechaRecomendada', db_comment='FechaRecomendada')  # Field name made lowercase.
    pro_fechalimite = models.DateField(db_column='pro_fechaLimite', db_comment='FechaLimite')  # Field name made lowercase.
    pro_fkactividad = models.ForeignKey(ManActividad, models.DO_NOTHING, db_column='pro_fkactividad', db_comment='Actividad')

    class Meta:
        managed = False
        db_table = 'man_proyecto'


class ManTarea(models.Model):
    tar_id = models.AutoField(primary_key=True, db_comment='Id')
    tar_nombre = models.CharField(max_length=255, db_comment='Nombre')
    tar_fkmateria = models.ForeignKey(ManMateria, models.DO_NOTHING, db_column='tar_fkmateria', db_comment='Materia')
    tar_fechainicio = models.DateField(db_column='tar_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    tar_fecharecomendada = models.DateField(db_column='tar_fechaRecomendada', db_comment='FechaRecomendada')  # Field name made lowercase.
    tar_fechalimite = models.DateField(db_column='tar_fechaLimite', db_comment='FechaLimite')  # Field name made lowercase.
    tar_fkactividad = models.ForeignKey(ManActividad, models.DO_NOTHING, db_column='tar_fkactividad', db_comment='Actividad')

    class Meta:
        managed = False
        db_table = 'man_tarea'


class ManTipoActividad(models.Model):
    tipact_id = models.AutoField(primary_key=True, db_comment='Id')
    tipact_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_tipo_actividad'


class ManTipoMateria(models.Model):
    tipmat_id = models.AutoField(primary_key=True, db_comment='Id')
    tipmat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_tipo_materia'


class ManTipoProyecto(models.Model):
    tippro_id = models.AutoField(primary_key=True, db_comment='Id')
    tippro_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'man_tipo_proyecto'


class ManTrabajo(models.Model):
    tra_id = models.AutoField(primary_key=True, db_comment='Id')
    tra_nombre = models.CharField(max_length=255, db_comment='Nombre')
    tra_fkcliente = models.ForeignKey(ManCliente, models.DO_NOTHING, db_column='tra_fkcliente', db_comment='Cliente')
    tra_fkdomicilio = models.ForeignKey(ManDomicilio, models.DO_NOTHING, db_column='tra_fkdomicilio', db_comment='Domicilio')
    tra_pago = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Pago')
    tra_fechainicio = models.DateField(db_column='tra_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    tra_fecharecomendada = models.DateField(db_column='tra_fechaRecomendada', db_comment='FechaRecomendada')  # Field name made lowercase.
    tra_fechalimite = models.DateField(db_column='tra_fechaLimite', db_comment='FechaLimite')  # Field name made lowercase.
    tra_fkactividad = models.ForeignKey(ManActividad, models.DO_NOTHING, db_column='tra_fkactividad', db_comment='Actividad')

    class Meta:
        managed = False
        db_table = 'man_trabajo'
