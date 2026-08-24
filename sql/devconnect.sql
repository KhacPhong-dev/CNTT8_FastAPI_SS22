create database if not exists devconnect;

use devconnect;

create table if not exists users (
    id int primary key auto_increment,
    username varchar(100) unique not null,
    email varchar(150) unique not null,
    hashed_password varchar(255) not null,
    role varchar(50) default 'user'
);
