import jsonpath

info = {
    "status": 1,
    "msg": "成功",
    'userId': 21,
    "data": {
        "total": "3",
        "list": [
            {
                "manageSystemId": "72",
                "userId": 2,
                "roleId": "1867",
                "roleName": "0927体系",
                "describe": "0927体系描述",
                "phone": 322222,
                "userName": 3,
                "enterpriseName": 2,
                "enterpriseId": "",
                "updateTime": 1697794597000,
                "createTime": 1697168751000,
                "userRoleList": 3
            },
            {
                "manageSystemId": "72",
                "userId": 3,
                "roleId": "1865",
                "roleName": "体系管理员",
                "describe": "体系管理员",
                "phone": 3,
                "userName": 2,
                "enterpriseName": 3,
                "enterpriseId": "",
                "updateTime": 1697168751000,
                "createTime": 1697168751000,
                "userRoleList": 3
            }
        ],
        "pageNum": 1,
        "pageSize": 10,
        "size": 3,
        "startRow": 1,
        "endRow": 3,
        "pages": 1,
        "prePage": 0,
        "nextPage": 0,
        "isFirstPage": 1,
        "isLastPage": 1,
        "hasPreviousPage": 1,
        "hasNextPage": 1,
        "navigatePages": 8,
        "navigatepageNums": [
            1
        ],
        "navigateFirstPage": 1,
        "navigateLastPage": 1,
        "lastPage": 1,
        "firstPage": 1
    },
    "ok": 1
}
# result = jsonpath.jsonpath(info, '$.data.list[0].describe')

# result = jsonpath.jsonpath(info, '$..data..roleName')
# res2 = jsonpath.jsonpath(info, '$..data..list[0,1].phone')
# print(res2)
# res3 = jsonpath.jsonpath(info, '$..data..list[(@.length-2)].phone')
# print(res3)
# res4 = jsonpath.jsonpath(info, '$..data..list[-1:].phone')  # 取得最后一个

# res5 = jsonpath.jsonpath(info, '$..data..list[?(@.userId>1 && @.roleId>1)].roleName')
# print(res5)
res6 = jsonpath.jsonpath(info, '$..data..list[::].roleId') #获取所有
# res6 = jsonpath.jsonpath(info, '$..data..list[*].roleId') #获取所有
print(res6)