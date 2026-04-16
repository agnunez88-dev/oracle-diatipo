import oracledb
import json

from datetime import date

connDiatipo = oracledb.connect(user='diatipo', password='1qazxsw2', dsn='127.0.0.1/freepdb1')

cursorDiatipo = connDiatipo.cursor()

with open('/home/rundeck/PycharmProjects/pythonProject/config.json','r') as file:
    connection = json.load(file)

with open('/home/rundeck/PycharmProjects/pythonProject/options.json','r') as file1:
    load_option = json.load(file1)

for con in connection:
    for database in connection[con]:
        db = database['database']
        username = database['user']
        passw = database['password']
        servicename = database['service_name']

        try:

            connection = oracledb.connect(user=username, password=passw, dsn=db,config_dir='/home/rundeck/PycharmProjects/pythonProject')

            cursor = connection.cursor()


            for opt in load_option['configuration']:

                # Collect data from database status
                if opt['option'] == 'database_status':
                    try:
                        profile = 'APLICACION'
                        status = 'INVALID'
                        cursor.execute("select distinct(inst.INSTANCE_NAME),inst.HOST_NAME,db.PLATFORM_NAME,"
                                       "trunc(db.CREATED) as Created,trunc(inst.STARTUP_TIME) as Startup, "
                                       "round((sysdate - inst.STARTUP_TIME),2)as uptime,db.LOG_MODE,"
                                       "inst.DATABASE_STATUS,inst.STATUS,db.OPEN_MODE from gv$database db, "
                                       "gv$instance inst")

                        row = cursor.fetchall()

                        for i in row:
                            data = dict(db=db,instance_name=i[0],
                            host_name = i[1],
                            platform_name = i[2],
                            created = i[3],
                            startup = i[4],
                            uptime = i[5],
                            log_mode = i[6],
                            database_status = i[7],
                            status = i[8],
                            open_mode = i[9],
                            insert_time = date.today())


                            try:
                                sql = f"""INSERT INTO database_status(db , instance_name, host_name, platform_name,
                                created,startup,uptime,log_mode,database_status,status,open_mode,insert_time) VALUES 
                                (:db , :instance_name, :host_name, :platform_name,
                                :created,:startup,:uptime,:log_mode,:database_status,:status,:open_mode,:insert_time)"""

                                cursorDiatipo.execute(sql,data)
                                connDiatipo.commit()
                            except Exception as error:
                                print("Oracle: No se puede insertar en la tabla database_status: " + str(error))

                    except Exception as error:
                        print("Oracle: No se puede seleccionar en las vistas gv$database y gv$instance: " + str(error))

                # Collect data from database size
                if opt['option'] == 'database_size':
                    try:
                        cursor.execute("select trunc(sysdate) as current_date, concat( round((select sum(bytes) /1024/1024/1024  data_size from dba_data_files)+(select nvl(sum(bytes),0) /1024/1024/1024 temp_size from dba_temp_files)+(select sum(bytes) /1024/1024/1024  redo_size from v$log)+(select sum(block_size*file_size_blks) /1024/1024/1024 controlfile_size from v$controlfile),2),' GB') as dbsize from dual")

                        row = cursor.fetchone()
                        data = dict(db=db,
                        current_date = row[0],
                        dbsize = row[1],
                        insert_time=date.today())

                        try:
                            sql = f"""INSERT INTO database_size(db , dbdate, dbsize, insert_time) values (:db,:current_date,:dbsize,:insert_time)"""
                            cursorDiatipo.execute(sql,data)
                            connDiatipo.commit()
                        except Exception as error:
                            print(
                                "Oracle: No se puede insertar en la tabla database_size: " + str(error))

                    except Exception as error:
                        print("Oracle: No se puede seleccionar en las vistas dba_data_files,dba_temp_files,v$log y v$controlfile: " + str(
                            error))

                # Collect data from Recovery size area
                if opt['option'] == 'db_recovery_file_dest':
                    try:
                        cursor.execute(
                            "select name as db_recovery_file_dest, ceil(space_limit/1024/1024) as total_mb,ceil(space_used/1024/1024) as used_mb, (ceil(space_limit/1024/1024)-ceil(space_used/1024/1024)) as free_mb, ceil((space_used/space_limit)*100) as porcentage from v$recovery_file_dest")

                        row = cursor.fetchone()

                        data = dict (db=db,
                        name = row[0],
                        total_mb = row[1],
                        used_mb = row[2],
                        free_mb = row[3],
                        porcentage = row[4],
                        insert_time=date.today())

                        try:
                            sql = f"""INSERT INTO db_recovery_file_dest(db , name, total_mb, used_mb, free_mb, porcentage, insert_time) VALUES (:db, :name, :total_mb, :used_mb,:free_mb, :porcentage,:insert_time)"""
                            cursorDiatipo.execute(sql,data)
                            connDiatipo.commit()
                        except Exception as error:
                            print(
                                "Oracle: No se puede insertar en la tabla db_recovery_file_dest: " + str(error))

                    except Exception as error:
                        print(
                            "Oracle: No se puede seleccionar en la vista db_recovery_file_dest: " + str(
                                error))

                # Collect data from RMAN
                if opt['option'] == 'rman':
                    cursor.execute("select '" + db + "' as database , START_TIME, END_TIME, INPUT_TYPE, OUTPUT_BYTES_DISPLAY,TIME_TAKEN_DISPLAY,status from sys.v_$rman_backup_job_details where  trunc(START_TIME) = trunc(sysdate)")

                    row = cursor.fetchone()
                    data = dict(
                    db = row[0],
                    START_TIME = row[1],
                    END_TIME = row[2],
                    INPUT_TYPE = row[3],
                    OUTPUT_BYTES_DISPLAY = row[4],
                    TIME_TAKEN_DISPLAY = row[5],
                    status = row[6],
                    insert_time=date.today())

                    try:
                        sql = f"""INSERT INTO rman(db , START_TIME, END_TIME, INPUT_TYPE,OUTPUT_BYTES_DISPLAY,
                        TIME_TAKEN_DISPLAY,status,insert_time) VALUES (:db , :START_TIME, :END_TIME, :INPUT_TYPE,
                        :OUTPUT_BYTES_DISPLAY,:TIME_TAKEN_DISPLAY,:status,:insert_time)"""
                        cursorDiatipo.execute(sql,data)
                        connDiatipo.commit()
                    except Exception as error:
                        print("No se puede insertar en la tabla rman: " + str(error))

                # Collect data from archived_log
                if opt['option'] == 'archived_log':
                    cursor.execute("select trunc(first_time) as log_day,count(*) as cant, round(sum(blocks*block_size)/1024/1024,2) as size_mb from v$archived_log where trunc(first_time)=trunc(sysdate-1) group by trunc(first_time)")

                    row = cursor.fetchone()
                    data = dict(
                    db = db,
                    log_day = row[0],
                    cant = row[1],
                    size_mb = row[2],
                    insert_time=date.today())

                    try:
                        sql = f"""INSERT INTO archived_log(db , log_day, cant, size_mb,insert_time) VALUES (:db , :log_day, :cant, :size_mb,:insert_time)"""
                        cursorDiatipo.execute(sql,data)
                        connDiatipo.commit()
                    except Exception as error:
                        print("No se puede insertar en la tabla archived_log: " + str(error))

                # Collect data from dba_users
                if opt['option'] == 'users_status':
                    try:
                        cursor.execute(f"select username,account_status,lock_date,expiry_date from dba_users where profile in ('{'APLICACION'}','{'USUARIO'}')")

                        row = cursor.fetchall()

                        for i in row:
                            data = dict(
                            db = db,
                            username = i[0],
                            account_status = i[1],
                            lock_date = i[2],
                            expiry_date = i[3],
                            insert_time=date.today())

                            try:
                                sql = f"""INSERT INTO users_status (db,username,account_status,lock_date,expiry_date,insert_time) VALUES (:db,:username,:account_status,:lock_date,:expiry_date,:insert_time)"""
                                cursorDiatipo.execute(sql,data)
                                connDiatipo.commit()
                            except Exception as error:
                                print(
                                    "Oracle: No se puede insertar en la tabla users_status: " + str(error))

                    except Exception as error:
                        print("Oracle: No se puede seleccionar en la vista dba_users: " + str(error))

                # Collect data from Invalid_Objects
                if opt['option'] == 'invalid_objects':
                    try:
                        profile='APLICACION'
                        status='INVALID'
                        cursor.execute(
                            f"select '{db}' as database , owner,object_name,object_type,last_ddl_time,status from "
                            f"dba_invalid_objects inv, dba_users usr where inv.OWNER = usr.USERNAME and inv.status='"
                            f"{status}' and usr.PROFILE ='{profile}'")

                        row = cursor.fetchall()

                        for i in row:
                            data = dict(
                            db = i[0],
                            owner = i[1],
                            object_name = i[2],
                            object_type = i[3],
                            last_ddl_time = i[4],
                            status = i[5],
                            insert_time=date.today())

                            try:
                                sql = f"""INSERT INTO invalid_objects(db , owner, object_name, object_type, last_ddl_time,status,insert_time) VALUES (:db , :owner, :object_name, :object_type, :last_ddl_time,:status,:insert_time)"""
                                cursorDiatipo.execute(sql,data)
                                connDiatipo.commit()
                            except Exception as error:
                                print("Oracle: No se puede insertar en la tabla invalid_objects: " + str(error))

                    except Exception as error:
                        print("Oracle: No se puede seleccionar en la vista dba_invalid_objects: " + str(error))

                # Collect data from dba_scheduler_jobs
                if opt['option'] == 'disabled_job':
                    try:
                        profile = 'APLICACION'
                        state = 'DISABLED'
                        cursor.execute(
                            f"select '{db}' as database , owner,job_name,repeat_interval,enabled, state from "
                            f"dba_scheduler_jobs sjob, dba_users usr where sjob.OWNER = usr.USERNAME and "
                            f"sjob.state='{state}' and usr.PROFILE ='{profile}'")

                        row = cursor.fetchall()

                        for i in row:
                            data= dict(
                            db = i[0],
                            owner = i[1],
                            job_name = i[2],
                            repeat_interval = i[3],
                            enabled = i[4],
                            state = i[5],
                            insert_time=date.today())

                            try:
                                sql = f"""INSERT INTO dba_scheduler_jobs(db,owner,job_name,repeat_interval,enabled, state,insert_time) VALUES (:db,:owner,:job_name,:repeat_interval,:enabled, :state,:insert_time)"""
                                cursorDiatipo.execute(sql,data)
                                connDiatipo.commit()
                            except Exception as error:
                                print("Oracle: No se puede insertar en la tabla dba_scheduler_jobs: " + str(
                                    error))

                    except Exception as error:
                        print(
                            "Oracle: No se puede seleccionar en la vista DBA_SCHEDULER_JOBS: " + str(
                                error))

                # Collect data from index_Objects
                if opt['option'] == 'index_objects':
                    try:
                        profile = 'APLICACION'
                        status = 'UNUSABLE'
                        cursor.execute(
                            f"select '{db}' as database , owner,index_name,index_type,table_name,tablespace_name,partitioned,status from "
                            f"dba_indexes inv, dba_users usr where inv.OWNER = usr.USERNAME and inv.status='"
                            f"{status}' and usr.PROFILE ='{profile}'")

                        row = cursor.fetchall()

                        for i in row:
                            data = dict(
                                db=i[0],
                                owner=i[1],
                                index_name=i[2],
                                index_type=i[3],
                                table_name=i[4],
                                tablespace_name=i[5],
                                partitioned=i[6],
                                status=i[7],
                                insert_time=date.today())

                            try:
                                sql = f"""INSERT INTO index_objects(db , owner, index_name, index_type, 
                                table_name,tablespace_name,partitioned,status,insert_time) VALUES (:db , 
                                :owner, :index_name, :index_type, :table_name,:tablespace_name,:partitioned,
                                :status,:insert_time)"""
                                cursorDiatipo.execute(sql, data)
                                connDiatipo.commit()
                            except Exception as error:
                                print(
                                    "Oracle: No se puede insertar en la tabla index_objects: " + str(error))

                    except Exception as error:
                        print("Oracle: No se puede seleccionar en las vistas dba_indexes o dba_users: " + str(error))



        except Exception as error:
            print('No se puede conectar a: ' + db + ':' + str(error))

cursor.close()
connection.close()

# free resources
cursorDiatipo.close()
connDiatipo.close()

