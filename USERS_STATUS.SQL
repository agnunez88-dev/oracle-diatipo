DROP TABLE DIATIPO.USERS_STATUS CASCADE CONSTRAINTS;

CREATE TABLE DIATIPO.USERS_STATUS
(
  ID              NUMBER(11)                    NOT NULL,
  DB              VARCHAR2(50 BYTE)             NOT NULL,
  USERNAME        VARCHAR2(50 BYTE)             NOT NULL,
  ACCOUNT_STATUS  VARCHAR2(50 BYTE)             NOT NULL,
  LOCK_DATE       VARCHAR2(50 BYTE),
  EXPIRY_DATE     VARCHAR2(50 BYTE),
  INSERT_TIME     DATE                          NOT NULL
)
TABLESPACE DIATIPO
PCTFREE    10
INITRANS   1
MAXTRANS   255
STORAGE    (
            INITIAL          64K
            NEXT             1M
            MINEXTENTS       1
            MAXEXTENTS       UNLIMITED
            PCTINCREASE      0
            BUFFER_POOL      DEFAULT
           )
LOGGING 
NOCOMPRESS 
NOCACHE;


ALTER TABLE DIATIPO.USERS_STATUS ADD (
  PRIMARY KEY
  (ID)
  USING INDEX
    TABLESPACE DIATIPO
    PCTFREE    10
    INITRANS   2
    MAXTRANS   255
    STORAGE    (
                INITIAL          64K
                NEXT             1M
                MINEXTENTS       1
                MAXEXTENTS       UNLIMITED
                PCTINCREASE      0
                BUFFER_POOL      DEFAULT
               )
  ENABLE VALIDATE);


--  There is no statement for index DIATIPO.SYS_C0013350.
--  The object is created when the parent object is created.

DROP SEQUENCE DIATIPO.USERS_STATUS_SEQ;

CREATE SEQUENCE DIATIPO.USERS_STATUS_SEQ
  START WITH 1
  MAXVALUE 999999999999999999999999999
  MINVALUE 1
  NOCYCLE
  CACHE 20
  NOORDER
  NOKEEP
  NOSCALE
  GLOBAL;


CREATE OR REPLACE TRIGGER DIATIPO.USERS_STATUS_TRG
BEFORE INSERT
ON DIATIPO.USERS_STATUS
REFERENCING NEW AS New OLD AS Old
FOR EACH ROW
BEGIN
-- For Toad:  Highlight column ID
  :new.ID := USERS_STATUS_SEQ.nextval;
END USERS_STATUS_TRG;
/
