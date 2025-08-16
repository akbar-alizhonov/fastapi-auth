from pydantic import BaseModel


class SRolesBase(BaseModel):
    id: int
    name: str
    description: str


class SAccessRolesRulesSettingsBase(BaseModel):
    role: SRolesBase
    element: SRolesBase
    read_permission: bool
    read_all_permission: bool
    create_permission: bool
    update_permission: bool
    update_all_permission: bool
    delete_permission: bool
    delete_all_permission: bool


class SUserHasPermission(BaseModel):
    element: str
    action: str