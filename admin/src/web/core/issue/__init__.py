from src.web.core.database import db
from src.web.core.issue.issue import Issue


def create_issue(name, email, message):
    issue = Issue(name=name, email=email, message=message)
    db.session.add(issue)
    db.session.commit()
    return issue


# Falta la paginación
def get_issues():
    return Issue.query

def get_issues_limited():
    return Issue.query.limit(10)


def get_issue_by_id(id):
    return Issue.query.filter_by(id=id).first()


def update_issue(id, name, email, message):
    issue = get_issue_by_id(id)
    issue.name = name
    issue.email = email
    issue.message = message
    db.session.commit()
    return issue


def delete_issue(id):
    issue = get_issue_by_id(id)
    db.session.delete(issue)
    db.session.commit()
    return issue


def add_comment_ser(comment, issue_id):
    issue = get_issue_by_id(issue_id)
    issue.comment=comment
    db.session.commit()
    return issue

def assign_state_ser(state, issue_id):
    issue = get_issue_by_id(issue_id)
    issue.status=state
    db.session.commit()
    return issue
