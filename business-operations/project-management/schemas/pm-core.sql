-- Project & Agile Task Management PostgreSQL Schema (Projects, Sprints, Issues, Time Logs)

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE pm_projects (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  key TEXT UNIQUE NOT NULL, -- e.g. 'ENG'
  name TEXT NOT NULL,
  description TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE pm_sprints (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID NOT NULL REFERENCES pm_projects(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  start_date DATE,
  end_date DATE,
  status TEXT NOT NULL DEFAULT 'planned' CHECK (status IN ('planned', 'active', 'completed'))
);

CREATE TABLE pm_issues (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID NOT NULL REFERENCES pm_projects(id) ON DELETE CASCADE,
  sprint_id UUID REFERENCES pm_sprints(id) ON DELETE SET NULL,
  sequence_num INT NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  status TEXT NOT NULL DEFAULT 'backlog' CHECK (status IN ('backlog', 'todo', 'in_progress', 'in_review', 'done')),
  priority TEXT NOT NULL DEFAULT 'medium' CHECK (priority IN ('urgent', 'high', 'medium', 'low')),
  assignee_id UUID,
  estimate_points INT,
  due_date DATE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (project_id, sequence_num)
);

CREATE TABLE pm_time_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  issue_id UUID NOT NULL REFERENCES pm_issues(id) ON DELETE CASCADE,
  user_id UUID NOT NULL,
  minutes INT NOT NULL CHECK (minutes > 0),
  logged_date DATE NOT NULL DEFAULT CURRENT_DATE,
  note TEXT
);
