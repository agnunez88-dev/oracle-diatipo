import oracledb
import json
import re

from datetime import date, timedelta

import urllib3

with open('/home/rundeck/PycharmProjects/pythonProject/options.json','r') as file:
    load_option = json.load(file)

fileout = open("/var/www/html/diatipo/html-table.html", "w")

fileout.write('<html>')
fileout.write('<head>')
fileout.write('<title> Diatipo </title>')
fileout.write('</head>')
fileout.write('<body>')
fileout.write('<h1> Diatipo Oracle Database </h1>')

current_date = date.today().strftime('%d-%m-%Y')

fileout.write('<h2> Fecha: ' + str(current_date) + '</h2>')

header = False

# connection parameters for MariaDB
conn_params = {
    "user": "diatipo",
    "password": "1qazxsw2",
    "host": "localhost",
    "database": "diatipo"
}

connDiatipo = oracledb.connect(user='diatipo', password='1qazxsw2', dsn='127.0.0.1/freepdb1')

cursorDiatipo = connDiatipo.cursor()

try:

    for opt in load_option['configuration']:

        # Details for database status
        if opt['option'] == 'database_status':
            header = False
            fileout.write('<h2>Database status</h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute("select db as database, instance_name, host_name, platform_name, created,startup,uptime,log_mode,"
                f"database_status,status,open_mode from database_status where insert_time =trunc(sysdate) order by to_number(uptime) desc")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    if column == 'READ WRITE':
                        table += "    <td bgcolor=#92D050>" + str(column) + "</td>\n"
                    else:
                        table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for database size
        if opt['option'] == 'database_size':
            header = False
            fileout.write('<h2> Database size </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(
                f"select db as database, dbsize from database_size where insert_time =trunc(sysdate)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for Recovery size area
        if opt['option'] == 'db_recovery_file_dest':
            header = False
            fileout.write('<h2> Recovery size area </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(
                f"select db as database, name as db_recovery_file_dest, total_mb, used_mb,free_mb, porcentage from db_recovery_file_dest where insert_time =trunc(sysdate)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                cont = 0  # This is for get value in porcentage column
                for column in fila:
                    if re.fullmatch("\d+", str(column)):
                        if cont == 5 and int(column) >= 90:
                            table += "    <td bgcolor=#F0FF5D>" + column + "</td>\n"
                        else:
                            cont = cont + 1
                            table += "    <td>" + str(column) + "</td>\n"
                    else:
                        cont = cont + 1
                        table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for RMAN
        if opt['option'] == 'rman':
            header = False
            fileout.write('<h2> RMAN backup size </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(f"select db as database,start_time, end_time, input_type, output_bytes_display,time_taken_display,status from rman where insert_time =trunc(sysdate)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    if column == 'COMPLETED':
                        table += "    <td bgcolor=#92D050>" + str(column) + "</td>\n"
                    else:
                        table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for archived_log
        if opt['option'] == 'archived_log':
            header = False
            fileout.write('<h2> Archived log size </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute("select db as database,log_day as day, cant as cant_redo, size_mb from archived_log where log_day =trunc(sysdate-1)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for RMAN
        if opt['option'] == 'index_objects':
            header = False
            fileout.write('<h2> Indexes Status </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(
                f"select db as database,owner, index_name, index_type, table_name,tablespace_name,partitioned,status from index_objects where insert_time =trunc(sysdate)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    if column == 'UNUSABLE':
                        table += "    <td bgcolor=red>" + str(column) + "</td>\n"
                    else:
                        table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for locked users
        if opt['option'] == 'users_status':
            header = False
            fileout.write('<h2> Locked users </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(f"select db as database,username,account_status,lock_date from users_status where account_status='{'LOCKED'}'and insert_time =trunc(sysdate)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

        # Details for Expired users
        if opt['option'] == 'users_status':
            header = False
            fileout.write('<h2> Expired users </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(
                f"select db as database,username,account_status,expiry_date from users_status where account_status like'{'%EXPIRED%'}'and insert_time =trunc(sysdate)")

            # Create the table's column headers
            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table)

            # Details for User next to expiry
            if opt['option'] == 'users_status':
                header = False
                fileout.write('<h2> User next to expiry </h2>')
                table = "<table border=1 style=margin-bottom:30px>\n"
                cursorDiatipo.execute(
                    f"select db as database,username,account_status,expiry_date, (to_date(expiry_date)-insert_time)  "
                    f"days_to_expiry from diatipo.users_status where account_status like '{'%OPEN%'}' and "
                    f"expiry_date<>'{'None'}' and expiry_date > trunc(sysdate)"
                    f"and insert_time =trunc(sysdate) group by db, username, account_status,expiry_date,"
                    f"days_to_expiry  HAVING days_to_expiry < 20")

                # Create the table's column headers
                if not header:
                    table += "  <tr>\n"
                    for column in cursorDiatipo.description:
                        table += "    <th>" + column[0] + "</th>\n"
                    table += "  </tr>\n"

                    header = True

                # Create the table's row data
                for fila in cursorDiatipo:
                    table += "  <tr>\n"
                    for column in fila:
                        if re.fullmatch("\d+",str(column)):
                            if int(column) <= 5:
                                table += "    <td bgcolor=#F0FF5D>" + str(column) + "</td>\n"
                            else:
                                table += "    <td>" + str(column) + "</td>\n"
                        else:
                            table += "    <td>" + str(column) + "</td>\n"
                    table += "  </tr>\n"
                table += "</table>"
                fileout.writelines(table)

        # Details for invalid objects
        if opt['option'] == 'invalid_objects':
            header = False
            fileout.write('<h2> Invalid objects per Database </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(
                f"select ' ' as No, db as database, owner, object_name, object_type,last_ddl_time,status from invalid_objects "
                f"where insert_time =trunc(sysdate) order by last_ddl_time desc")

            # Create the table's column headers

            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            cont = 1

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    if column == ' ':
                        table += "    <td>" + str(cont) + "</td>\n"
                        cont = cont+1
                    if column == 'INVALID':
                        table += "    <td bgcolor=red>" + str(column) + "</td>\n"
                    if column != ' ' and column != 'INVALID':
                        table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table + '\n')

        # Details for disable_jobs
        if opt['option'] == 'disabled_job':
            header = False
            fileout.write('<h2> Disabled jobs per Database </h2>')
            table = "<table border=1 style=margin-bottom:30px>\n"
            cursorDiatipo.execute(
                f"select db as database, owner,job_name,repeat_interval, enabled, state from dba_scheduler_jobs where insert_time =trunc(sysdate)")

            # Create the table's column headers

            if not header:
                table += "  <tr>\n"
                for column in cursorDiatipo.description:
                    table += "    <th>" + column[0] + "</th>\n"
                table += "  </tr>\n"

                header = True

            # Create the table's row data
            for fila in cursorDiatipo:
                table += "  <tr>\n"
                for column in fila:
                    if column == 'INVALID':
                        table += "    <td bgcolor=red>" + str(column) + "</td>\n"
                    else:
                        table += "    <td>" + str(column) + "</td>\n"
                table += "  </tr>\n"
            table += "</table>"
            fileout.writelines(table + '\n')

except Exception as error:
    print(error)

fileout.write('</body>')
fileout.write('</html>')

fileout.close()


connDiatipo.close()

